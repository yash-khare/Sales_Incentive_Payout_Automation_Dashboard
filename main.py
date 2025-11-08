from etl import generate_mock_data, compute_payouts

def main():
    print("🚀 Starting Amex Incentive Compensation Pipeline...\n")

    print("📂 Step 1: Generating mock data files...")
    generate_mock_data()
    print("✅ Data generation completed.\n")

    print("💰 Step 2: Computing payouts and generating output files...")
    compute_payouts()
    print("✅ Payout computation completed.\n")

    print("🎯 Pipeline finished successfully!")
    print("Check the 'output/' folder for final datasets ready for Power BI dashboarding.")

if __name__ == "__main__":
    main()