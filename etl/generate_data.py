import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

def generate_mock_data():
    regions=['North','South','East','West']
    roles=['AE','Senior AE','Manager']

    rep_data=[]
    rep_id=1101

    for region in regions:
        for i in range(25):
            role=random.choice(roles)
            rep_data.append({
                'rep_id':rep_id,
                'rep_name':f'rep_{rep_id}',
                'region':region,
                'role':role,
                'hire_date':datetime(2021, random.randint(1,12), random.randint(1,28)).strftime("%Y-%m-%d")  
            })
            rep_id+=1

    rep_df=pd.DataFrame(rep_data)
    rep_df.to_csv("data/rep_master.csv", index=False)

    print("rep_master.csv created successfully!")
    print(rep_df.head())

    quota_list=[]

    for index, row in rep_df.iterrows():
        for month in range(1,13):
            if(row['role']=='AE'):
                quota=random.randint(80000, 120000)
            elif(row['role']=='Senior AE'):
                quota=random.randint(100000,150000)
            else:
                quota = random.randint(120000, 160000)
            
            quota_list.append({
                'rep_id':row['rep_id'],
                'month':f'2024-{month:02d}',
                'monthly_quota':quota
            })

    quotas_df=pd.DataFrame(quota_list)
    quotas_df.to_csv('data/quotas.csv', index=False)

    print("quotas.csv created successfully!")
    print(quotas_df.head(10))

    products = ["Credit_Card", "Lending", "Insurance", "Travel", "Merchant"]
    channels = ["Online", "Branch", "Partner"]

    transactions=[]

    start_date = datetime(2024, 1, 1)
    end_date = datetime(2024, 12, 31)
    date_range=pd.date_range(start_date,end_date,freq='D')

    for key, rep in rep_df.iterrows():
        role=rep['role']

        if(role=='AE'):
            avg_daily_tx=3
        elif(role=='Senior AE'):
            avg_daily_tx=2
        else:
            avg_daily_tx=1
        
        for d in date_range:
            tx_count=np.random.poisson(avg_daily_tx)
            for each_tx in range(tx_count):
                transactions.append({
                    'trans_id':f'T{random.randint(100000,999999)}',
                    'trans_date':d.strftime('%Y-%m-%d'),
                    'rep_id': rep["rep_id"],
                    'product': random.choice(products),
                    'channel': random.choice(channels),
                    'amount':round(np.random.normal(4000, 1500), 2)
                })

    transactions_df=pd.DataFrame(transactions)
    transactions_df=transactions_df.query("amount>0")
    transactions_df.to_csv('data/transactions.csv', index=False)

    print(f"transactions.csv created successfully with {len(transactions_df)} rows!")
    print(transactions_df.head(10))

    rules = [
        {"band_min": 0.0, "band_max": 0.8, "rate": 0.00, "accelerator": 1.00, "cap_multiplier": 1.00, "desc": "<80% attainment = no payout"},
        {"band_min": 0.8, "band_max": 1.0, "rate": 0.08, "accelerator": 1.00, "cap_multiplier": 1.00, "desc": "80%-100% at 8%"},
        {"band_min": 1.0, "band_max": 1.2, "rate": 0.10, "accelerator": 1.05, "cap_multiplier": 1.10, "desc": "100%-120% at 10% + 5% accel"},
        {"band_min": 1.2, "band_max": 9.99, "rate": 0.12, "accelerator": 1.10, "cap_multiplier": 1.20, "desc": ">120% at 12% + 10% accel"}
    ]

    payout_rules_df = pd.DataFrame(rules)
    payout_rules_df.to_csv("data/payout_rules.csv", index=False)

    print("payout_rules.csv created successfully!")
    print(payout_rules_df)

    eligibility_list = []
    for key, rep in rep_df.iterrows():
        for month in range(1, 13):
        
            eligible_flag = 0 if random.random() < 0.08 else 1
            eligibility_list.append({
                "rep_id": rep["rep_id"],
                "month": f"2024-{month:02d}",
                "eligible_flag": eligible_flag
            })

    eligibility_df = pd.DataFrame(eligibility_list)
    eligibility_df.to_csv("data/eligibility.csv", index=False)
    print("eligibility.csv created successfully!")
    print(eligibility_df.head(10))

    adjustment_list = []
    for key, rep in rep_df.iterrows():
        for month in range(1, 13):
        
            if random.random() < 0.20:
                amount = int(random.gauss(0, 3000))  # mix of +ve and -ve values
                adj_type = "spot_award" if amount >= 0 else "clawback"
                adjustment_list.append({
                    "rep_id": rep["rep_id"],
                    "month": f"2024-{month:02d}",
                    "adjustment_amount": amount,
                    "adjustment_type": adj_type,
                    "notes": "Auto-generated"
                })

    adjustments_df = pd.DataFrame(adjustment_list)
    adjustments_df.to_csv("data/adjustments.csv", index=False)
    print("adjustments.csv created successfully!")
    print(adjustments_df.head(10))