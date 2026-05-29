# InsightIQ — Retail Business Intelligence & Data Analytics Platform

InsightIQ is a portfolio-ready Business Intelligence and Data Analytics project. It analyzes retail sales, customer behavior, inventory health, regional performance, and revenue forecasting through an interactive dashboard.

## Project Highlights

- Executive KPI dashboard for revenue, profit, orders, customers, and margin
- Sales trend analysis by month, category, region, and channel
- Customer segmentation into Low, Medium, High, and VIP groups
- Inventory alerting for low-stock products
- AI-style business insight summaries
- 3-month revenue forecasting using machine learning
- Excel executive report export
- Clean structure for GitHub, resume, and interview demos

## Tech Stack

- Python
- Streamlit
- Pandas
- Plotly
- Scikit-learn
- Excel reporting with OpenPyXL

## How to Run

```bash
python -m venv .venv
source .venv/bin/activate   # Mac/Linux
# .venv\Scripts\activate    # Windows

pip install -r requirements.txt
python src/data_generator.py
streamlit run app.py
```

## Folder Structure

```text
InsightIQ_BI_Project/
├── app.py
├── requirements.txt
├── README.md
├── data/
│   ├── retail_sales.csv
│   └── inventory.csv
├── src/
│   ├── data_generator.py
│   ├── etl.py
│   ├── analytics.py
│   └── forecast.py
├── docs/
│   ├── project_brief.md
│   └── resume_bullets.md
└── notebooks/
    └── analysis_walkthrough.md
```

## Resume Bullets

- Built an interactive BI dashboard analyzing 13K+ retail transactions using Python, Pandas, Streamlit, and Plotly.
- Developed ETL workflows to clean, transform, aggregate, and export sales, inventory, and customer data into executive reports.
- Implemented revenue forecasting with Scikit-learn to support short-term business planning and trend analysis.
- Designed KPI views for revenue, profit margin, customer segmentation, regional performance, and inventory risk.

## Interview Explanation

This project simulates a real business analytics workflow. I generated a retail dataset, built ETL logic to clean and summarize the data, created dashboards for business users, added customer segmentation, inventory risk tracking, and a simple forecasting model. The goal was to turn raw sales data into actionable insights for leadership and operations teams.
