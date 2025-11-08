# 💼 Sales Incentive Payout Automation Dashboard

### 📊 *An End-to-End Data Analytics & Automation Project*

---

## 🧩 Project Overview

The **Sales Incentive Payout Automation Dashboard** is a complete, end-to-end data analytics and automation project designed to replicate how companies like **American Express** or **ZS Associates** calculate, validate, and visualize sales incentive payouts for large sales teams.

The project automates:
- Incentive computation based on performance and quota attainment
- Data validation and aggregation across multiple inputs
- Executive-level visualization through an **interactive Power BI dashboard**

This project demonstrates a strong blend of:
- **Data Engineering** (ETL pipeline, modular Python scripts)
- **Data Analytics** (payout logic, KPI generation)
- **Data Visualization** (insightful Power BI dashboards)

---

## 🏗️ Project Structure

Sales_Incentive_Payout_Automation_Dashboard/
│
├── data/ # Input datasets (auto-generated via ETL)
│ ├── rep_master.csv
│ ├── quotas.csv
│ ├── transactions.csv
│ ├── payout_rules.csv
│ ├── eligibility.csv
│ └── adjustments.csv
│
├── etl/ # ETL pipeline scripts
│ ├── generate_data.py # Generates realistic mock data
│ ├── compute_payouts.py # Applies business logic and computes payouts
│ ├── init.py # Initializes ETL package
│
├── output/ # Final processed datasets for dashboard
│ ├── dim_reps.csv
│ ├── dim_quotas.csv
│ ├── fact_payouts.csv
│ ├── fact_eligibility.csv
│ ├── fact_adjustments.csv
│ ├── val_high_attainment.csv
│ ├── val_ineligible_payouts.csv
│ └── validation_summary.csv
│
├── dashboard/
│ └── Sales Incentive Plan Dashboard.pbix # Power BI visualization
│
├── screenshots/
│ ├── page1_Executive_Summary.png
│ ├── page2_Rep_Performance.png
│ └── page3_Rep_Detail_View.png
│
├── main.py # Orchestrator for the full ETL pipeline
├── requirements.txt # Python dependencies
└── README.md

---

## ⚙️ Pipeline Workflow

The entire pipeline automates the incentive payout process in three simple steps:

### 1️⃣ Data Generation
**Script:** `etl/generate_data.py`  
- Simulates 100+ sales representatives across 4 regions and 3 roles (AE, Sr AE, Manager)  
- Generates realistic:
  - Rep master details  
  - Monthly quota targets  
  - Daily sales transactions  
  - Eligibility flags  
  - Adjustment records  
  - Incentive payout rules  

📂 **Output:** CSVs saved in `/data/`

---

### 2️⃣ Payout Computation
**Script:** `etl/compute_payouts.py`  
- Cleans, merges, and validates all input datasets  
- Calculates:
  - Quota attainment
  - Payouts based on rule bands and accelerators
  - Adjustments (spot awards / clawbacks)  
- Creates final **fact and dimension tables** for reporting  

📂 **Output:** Clean processed datasets in `/output/`

---

### 3️⃣ Dashboard Visualization
**File:** `dashboard/Sales Incentive Plan Dashboard.pbix`  
- Connects directly to the `/output/` folder  
- Interactive Power BI dashboard with 3 views:
  - Executive Summary  
  - Rep Performance Overview  
  - Detailed Rep-Level Insights  

---

## 📈 Dashboard Preview

### Executive Summary
![Executive Summary](screenshots/page1_Executive_Summary.png)

### Rep Performance
![Rep Performance](screenshots/page2_Rep_Performance.png)

### Detailed Rep View
![Detailed Rep View](screenshots/page3_Rep_Detail_View.png)

---

## 🧮 Business Rules Implemented

| Attainment Band | Payout Rate | Accelerator | Description |
|-----------------|-------------|--------------|--------------|
| `< 80%` | 0% | 1.00 | No payout |
| `80% - 100%` | 8% | 1.00 | Base payout |
| `100% - 120%` | 10% | 1.05 | +5% accelerator |
| `> 120%` | 12% | 1.10 | +10% accelerator |

**Additional Rules:**
- ~8% of reps marked ineligible each month (eligibility flag = 0)  
- 20% of reps receive positive or negative adjustments (spot awards / clawbacks)  
- Negative transactions automatically filtered out for realistic simulation  

---

✅ **Result**

- Input data generated under `/data/`  
- Processed, validated output saved in `/output/`

---

### 4️⃣ Open Power BI Dashboard

1. Launch **`dashboard/Sales Incentive Plan Dashboard.pbix`** in Power BI Desktop  
2. Connect it to the `/output/` folder as a data source  
3. Click **Refresh** to update visuals with the latest computed results  

---

## 🧰 Tech Stack

| Layer | Technology Used |
|-------|-----------------|
| Programming | Python (pandas, numpy) |
| Storage | CSV (structured data) |
| Visualization | Power BI |
| Version Control | Git + GitHub |
| OS | Windows 10 |
| Environment | Python 3.9+ |

---

## 💼 Business Use Case

This project mirrors **real incentive compensation systems** used by organizations such as:

- American Express  
- ZS Associates  
- Pfizer  
- Deloitte  
- Cognizant  

and demonstrates:

- **Quota-based performance analysis**  
- **Automated payout computation**  
- **Exception management (eligibility & adjustments)**  
- **Insightful KPI visualization**

---

## ✨ Key Highlights

✅ End-to-end ETL automation in Python  
✅ Business-rule-driven payout logic  
✅ Scalable, modular folder design  
✅ Power BI dashboard with actionable insights  
✅ Clean and production-ready codebase  

---

## 📈 Dashboard Preview

Below are the key pages from the **Sales Incentive Plan Dashboard** built in Power BI:

### 🟦 Page 1 – Executive Summary
A high-level overview of total payout, attainment, and regional performance.

![Executive Summary](screenshots/page1_Executive_Summary.png)

---

### 🟩 Page 2 – Rep Performance Overview
Comparative insights across regions, roles, and quota attainment distribution.

![Rep Performance](screenshots/page2_Rep_Performance.png)

---

### 🟨 Page 3 – Detailed Rep View
Individual rep-level performance with eligibility, adjustments, and payout breakdown.

![Rep Detail View](screenshots/page3_Rep_Detail.png)

## 👨‍💻 Author

**Yash Khare**  
Data Analytics | SQL | Python | AWS | Power BI  
📍 Delhi, India  

🔗 [LinkedIn](https://www.linkedin.com/in/yash-khare-3a9ba021b/)
