# Retail Customer Analytics System

**SQL analysis · Python automation · Power BI dashboard · Pareto & retention analysis**

---

## Dashboard Preview

![Retail Sales Dashboard](images/retail_dashboard.png)

---

## 1. Project Overview

This project analyzes online retail transaction data to understand sales patterns, customer behavior, and business performance. It uses Python for data preparation, SQL for analysis, and Power BI for visualization.

The dataset is the Online Retail II dataset from the UCI Machine Learning Repository. It contains transaction records from a UK-based online retailer for 2009–2011.

---

## 2. Business Problem

Retailers need to answer questions such as:

- How much revenue are we generating, and how is it changing over time?
- Which products and countries drive the most sales?
- Who are our most valuable customers?
- What share of customers come back to buy again?

This project addresses these questions using a structured data pipeline and SQL analysis.

---

## 3. Tools Used

| Tool | Purpose |
|------|---------|
| Python | Data download, cleaning, and automation |
| pandas | Data manipulation and cleaning |
| SQLite | Database storage and querying |
| SQL | Analytical queries (aggregations, window functions, CTEs) |
| Power BI | Dashboards and reporting |

---

## 4. Data Process

1. **Download** – Python script fetches the Excel file from UCI and saves it locally.
2. **Clean** – Python script loads both sheets (2009–2010 and 2010–2011), removes cancelled invoices and invalid rows, and creates derived columns (revenue, year, month).
3. **Load** – Python script creates a SQLite database and loads the cleaned data into a `retail_transactions` table.
4. **Analyze** – SQL queries compute metrics such as revenue, order counts, and customer behavior.
5. **Visualize** – Power BI dashboard presents the results.

---

## 5. Key Metrics

- Total revenue
- Total orders
- Monthly revenue trend
- Top products by revenue
- Revenue by country
- Customer lifetime value
- Repeat customer rate
- Average order value
- Year-over-year growth

---

## 6. Key Findings

From the analysis of this dataset:

- United Kingdom accounts for most of the revenue.
- A small share of customers contributes a large portion of total revenue (Pareto-style pattern).
- Around 72% of customers place more than one order.
- Revenue in 2011 is slightly lower than in 2010.
- Seasonal patterns appear in monthly revenue.

---

## 7. How to Run the Project

**Prerequisites:** Python 3.8+

1. Clone the repository and go to the project folder.

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Run the pipeline in order:
   ```
   python data/download_data.py
   python notebooks/data_cleaning.py
   python sql/create_database.py
   python sql/run_analysis.py
   ```

4. For the Power BI dashboard, open the `.pbix` file in the `dashboard` folder and connect it to `data/cleaned_retail.csv` or `retail.db`.

---

## 8. Project Structure

```
Retail Customer Analytics System/
├── README.md
├── requirements.txt
├── data/
│   ├── download_data.py
│   ├── online_retail.xlsx      (after download)
│   └── cleaned_retail.csv      (after cleaning)
├── notebooks/
│   └── data_cleaning.py
├── sql/
│   ├── analysis_queries.sql
│   ├── create_database.py
│   └── run_analysis.py
├── dashboard/
│   └── (Power BI file)
└── retail.db                   (after create_database.py)
```

---

## 9. Skills Demonstrated

- **Data cleaning:** Handling missing values, invalid rows, and column name variations
- **SQL:** Aggregations, GROUP BY, window functions (RANK, SUM OVER), CTEs
- **Python:** Scripting, pandas, file I/O, error handling
- **Data pipeline:** End-to-end flow from raw data to analysis and reporting
- **Business analysis:** Revenue, customer value, and retention metrics

---

## 10. Contact

For questions or feedback about this project, open an issue on GitHub or reach out via your preferred contact method.
