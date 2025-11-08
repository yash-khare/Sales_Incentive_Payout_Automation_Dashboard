# American Express Incentive Compensation Analytics Dashboard

### 🎯 Objective

This Power BI dashboard simulates an **Incentive Compensation (IC) analytics system** for sales representatives at American Express.  
It tracks sales, quota attainment, payouts, and adjustments to provide visibility for both executives and field managers.

---

### 📊 Key Features

- **Executive Summary Page:**  
  Company-wide KPIs for total sales, payouts, and attainment trends.
- **Rep Performance Page:**  
  Dynamic filters (Region, Role, Month) and Top 10 performers chart.  
  Includes attainment vs payout scatter plot and detailed leaderboard.

- **Drillthrough Rep Detail Page:**  
  Personalized view showing monthly trends of sales, quota, and payouts.

---

### 🛠 Tools & Skills Used

- Power BI (Data Modeling, DAX, Drillthrough, Conditional Formatting)
- Python (Data Simulation, CSV Generation)
- SQL (Data Validation)
- Data Modeling (Star Schema: 4 dimensions + 2 fact tables)
- Data Visualization and KPI Design

---

### 🧩 Data Model

- `dim_reps` — Sales representative master data
- `dim_quotas` — Monthly quota targets
- `fact_payouts` — Aggregated payouts with attainment and rate logic
- `fact_adjustments` — Manual incentive adjustments

Relationships:

- 1:\* `dim_reps[rep_id] → fact_payouts[rep_id]`
- 1:\* `dim_quotas[rep_id] → fact_payouts[rep_id]`

---

### 💡 Insights Example

- High performers in the West region achieved >110% attainment with ~15% payout cap.
- Average attainment across roles = 97.3%.
- Early months show strong payout seasonality due to regional accelerators.

---

### 🧠 Developed by

**Yash Khare**
_Tech Stack: Power BI • Python • SQL • DAX_
