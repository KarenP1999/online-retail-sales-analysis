# Online Retail Sales Analysis (Portfolio Project)

## Project Overview
End-to-end data analytics project simulating an online retail business with 500 customers,
21 products across 4 categories, and 6,000 orders placed between Jan 2024 and Jun 2026.
The goal was to clean raw transactional data, answer key business questions with SQL,
explore trends with Python, and prepare a dashboard-ready dataset for Power BI/Tableau.

## Tools Used
`Python (pandas, matplotlib)` · `SQL (SQLite)` · `Excel/CSV` · `Power BI`

## Workflow

### 1. Data Cleaning (Python)
- Removed 15 duplicate order records
- Handled 30 missing `ship_date` values by imputing category-level median shipping time
- Standardized date types and engineered an `order_month` field for time-series analysis

### 2. SQL Analysis
Wrote 8 business-focused SQL queries covering:
- Overall sales, profit, and profit margin
- Monthly sales/profit trend and month-over-month growth
- Top 10 products by revenue and profit
- Regional and segment-level performance
- Customer lifetime value ranking
- Average shipping time by category
- Discount level vs. profit margin impact

See `analysis_queries.sql` for the full, tested query set.

### 3. Exploratory Data Analysis & Visualization (Python)
Generated 4 key visualizations (see `/charts` folder):
- Monthly sales & profit trend (line chart)
- Sales by category (bar chart)
- Sales share by region (pie chart)
- Top 10 products by profit (horizontal bar chart)

### 4. Dashboard-Ready Dataset
Exported `orders_clean_for_powerbi.csv` — a fully cleaned, analysis-ready file that can be
loaded directly into Power BI or Tableau to build an interactive dashboard (e.g. sales KPI
cards, regional map, category breakdown, and a monthly trend line with filters for
region/segment/category).

## Key Findings
- **Total Sales:** $2,606,683 | **Total Profit:** $893,655 | **Profit Margin:** 34.3%
- **Average Order Value:** $434.45
- Electronics and Furniture drive the largest share of profit
- Higher discount tiers (15–20%) show a measurably lower profit margin, suggesting
  discounting strategy is an area worth optimizing
- Sales show seasonal peaks that could inform inventory and marketing planning

## Files in This Project
| File | Description |
|---|---|
| `customers.csv`, `products.csv` | Reference/dimension tables |
| `orders_raw.csv` | Raw, uncleaned transactional data |
| `orders_clean_for_powerbi.csv` | Cleaned dataset, ready for BI tools |
| `analysis_queries.sql` | 8 tested SQL business-analysis queries |
| `clean_and_analyze.py` | Full Python cleaning + EDA + charting script |
| `charts/` | Exported PNG visualizations |

## Next Steps
- Build an interactive Power BI dashboard on top of the cleaned dataset
- Add cohort/retention analysis for repeat customers
- Forecast next-quarter sales using a simple time-series model

---
*This is a self-directed portfolio project using a realistic simulated dataset, built to
demonstrate an end-to-end data analytics workflow: cleaning → SQL → Python EDA → BI-ready output.*
