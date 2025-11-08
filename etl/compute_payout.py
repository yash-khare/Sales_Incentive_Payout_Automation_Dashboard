import pandas as pd
from pathlib import Path

def compute_payouts():
    BASE=Path(__file__).resolve().parents[1]
    DATA=BASE/'data'
    OUT=BASE/'output'

    reps=pd.read_csv(DATA/'rep_master.csv')
    quotas=pd.read_csv(DATA/'quotas.csv')
    transactions=pd.read_csv(DATA/'transactions.csv', parse_dates=['trans_date'])
    rules=pd.read_csv(DATA/'payout_rules.csv')
    eligibility=pd.read_csv(DATA/'eligibility.csv')
    adjustments=pd.read_csv(DATA/'adjustments.csv')

    print("All datasets loaded successfully!")
    print(f"Reps: {reps.shape}, Quotas: {quotas.shape}, Txns: {transactions.shape}")

    transactions['month']=transactions['trans_date'].dt.strftime('%Y-%m')
    monthly_sales=pd.DataFrame(transactions.groupby(['rep_id','month'], as_index=False).agg(
        total_sales=('amount','sum'),
        txn_count=('amount','count')
    ))

    df=monthly_sales.merge(quotas,on=['rep_id','month'],how='left')
    df['monthly_quota']=df['monthly_quota'].fillna(0)
    df['attainment']=(df['total_sales']/df['monthly_quota']).replace([float('inf')],0).fillna(0)

    def calc_payout(row):
        for key,rule in rules.iterrows():
            if(rule['band_min']<=row['attainment']<=rule['band_max']):

                payout_raw=rule['rate']*row['total_sales']*rule['accelerator']
                cap=rule['cap_multiplier']*0.25*row['monthly_quota']
                payout=min(payout_raw,cap)   
                
                return payout,f"rate={rule['rate']}, accel={rule['accelerator']}, cap_mult={rule['cap_multiplier']}"
        
        return 0.0, "No matching rule"

    df[['payout_calc','rule_applied']]=df.apply(lambda row: pd.Series(calc_payout(row)),axis=1)

    df=df.merge(eligibility, on=['rep_id', 'month'], how='left')
    df['payout_before_adj']=df.apply(lambda row: pd.Series(row['payout_calc']*row['eligible_flag']), axis=1)

    adj_sum=adjustments.groupby(['rep_id','month'], as_index=False)['adjustment_amount'].sum()
    df=df.merge(adj_sum,on=['rep_id','month'], how='left')
    df['adjustment_amount']=df['adjustment_amount'].fillna(0)
    df['final_payout']=(df['payout_before_adj']+df['adjustment_amount']).clip(lower=0)

    print("Adjustments applied successfully!")

    df.to_csv(OUT/'fact_payouts.csv', index=False)
    reps.to_csv(OUT/'dim_reps.csv', index=False)
    quotas.to_csv(OUT/'dim_quotas.csv', index=False)
    eligibility.to_csv(OUT/'fact_eligibility.csv', index=False)
    adjustments.to_csv(OUT / "fact_adjustments.csv", index=False)

    print("All output files exported successfully!")

    validations=[]

    neg=df[df['final_payout']<0]
    if not neg.empty:
        neg.to_csv(OUT/'val_negative_payout.csv', index=False)
        validations.append(('Negative_Payout',len(neg)))

    spike=df[df['attainment']>3]
    if not spike.empty:
        spike.to_csv(OUT/'val_high_attainment.csv', index=False)
        validations.append(('High_Attainment',len(spike)))

    ineligible=df[(df['eligible_flag']==0) & (df['final_payout']>0)]
    if not ineligible.empty:
        ineligible.to_csv(OUT/'val_ineligible_payout.csv', index=False)
        validations.append(('Ineligible_Paid', len(ineligible)))

    val_df=pd.DataFrame(validations, columns=['check_name', 'count'])
    val_df.to_csv(OUT/'validation_summary.csv', index=False)

    print('Validation checks completed!')
    print(val_df)