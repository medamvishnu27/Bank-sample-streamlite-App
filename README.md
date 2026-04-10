# 🏦 Advanced Bank Loan Analytics Dashboard

A fully-featured, dark-themed Streamlit dashboard that replicates and extends the Power BI Bank Loan Report — with dynamic filters, 6 analysis tabs, and 25+ interactive Plotly charts.

---

## ⚡ Quick Start

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Place your CSV next to the script
```
bank_loan_dashboard.py
financial_loan.csv        ← your data file
requirements.txt
```

### 3. Run
```bash
streamlit run bank_loan_dashboard.py
```

The app opens at **http://localhost:8501**

---

## 📊 Dashboard Tabs

| Tab | Contents |
|-----|----------|
| **Summary** | KPI cards, Good/Bad donut, Loan Status table, Grade breakdown |
| **Overview** | Monthly trends, US Choropleth map, Purpose / Employment / Home Ownership charts |
| **Trends** | Monthly area charts, histograms, box plots, stacked bars |
| **Risk Analysis** | Bad loan rates by Grade/Purpose, DTI & Rate violins, Sub-grade heatmap, Bubble chart |
| **Correlations** | Correlation matrix, scatter plots, scatter matrix |
| **Details** | Raw data grid, column selector, search, download CSV, descriptive stats |

---

## 🎛️ Sidebar Filters

- **Upload CSV** — drag-and-drop your own file
- **State** — filter by US state
- **Grade** — A through G
- **Purpose** — debt consolidation, car, medical, etc.
- **Loan Status** — Fully Paid, Charged Off, Current
- **Good vs Bad** — quick portfolio split
- **Loan Amount** — range slider
- **Interest Rate** — range slider
- **Chart Height** — resize all charts
- **Show Raw Table** — toggle data table

---

## 📁 Data Columns Used

| Column | Description |
|--------|-------------|
| `id` | Loan ID |
| `loan_amount` | Principal funded |
| `total_payment` | Total received |
| `int_rate` | Interest rate (decimal or %) |
| `dti` | Debt-to-income ratio |
| `installment` | Monthly installment |
| `annual_income` | Borrower income |
| `loan_status` | Fully Paid / Charged Off / Current |
| `grade`, `sub_grade` | Credit grade |
| `purpose` | Loan purpose |
| `home_ownership` | RENT / MORTGAGE / OWN |
| `emp_length` | Employment length |
| `address_state` | US state abbreviation |
| `issue_date` | Loan issue date |
| `term` | 36 or 60 months |
| `verification_status` | Income verification |

---

## 🛠️ Tech Stack
- **Streamlit** — app framework
- **Plotly** — all charts (scatter, bar, line, choropleth, violin, treemap, heatmap, matrix)
- **Pandas** — data wrangling
- **NumPy** — calculations
