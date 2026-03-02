# Retail Customer Analytics — Business Case Study

## 1. Background

A UK-based online retailer wanted to understand its sales and customer behavior. The business had transaction data from 2009 to 2011 but no structured analysis.

I built a pipeline to clean the data, load it into a database, and run SQL analysis. The goal was to answer business questions and support decisions on retention, product focus, and growth.

---

## 2. Business Questions

The analysis focused on:

- How much revenue are we making, and how is it changing over time?
- Which products and countries drive the most sales?
- Who are our most valuable customers?
- How much of our revenue comes from repeat vs one-time buyers?
- Is revenue concentrated in a small group of customers?
- How does performance compare year over year?

---

## 3. Analysis Approach

**Data pipeline**

1. Downloaded the Online Retail II dataset from UCI.
2. Cleaned the data in Python: removed cancelled invoices, invalid quantities and prices, and rows with missing customer IDs.
3. Loaded the cleaned data into SQLite.
4. Ran 12 SQL queries for revenue, orders, products, geography, and customer behavior.
5. Built a Power BI dashboard for reporting.

**Methods used**

- Aggregations and GROUP BY for totals and trends.
- Window functions (RANK, SUM OVER) for rankings and cumulative metrics.
- CTEs for multi-step logic.
- CASE statements for customer segments.

---

## 4. SQL Insights

**Revenue and orders**

- Total revenue over the period is about £17.7M.
- Around 37,000 distinct orders.
- Average order value is about £480.

**Geography**

- UK accounts for most revenue.
- EIRE, Netherlands, Germany, and France follow.
- International markets are smaller but present.

**Products**

- Top products include cake stands, T-light holders, and paper craft items.
- Postage and manual charges also appear in the top revenue list.

**Monthly trend**

- Revenue varies by month.
- September 2010 stands out as a strong month.
- December 2009 shows a clear seasonal spike.

---

## 5. Customer Behavior Findings

**Lifetime value**

- The top customers have lifetime values over £600K.
- Order frequency varies: some high-value customers place many small orders, others fewer large ones.
- First and last purchase dates show a mix of long-term and newer customers.

**Order patterns**

- Most customers place more than one order.
- A small group places a very high number of orders.
- High-value customers tend to buy over multiple years.

---

## 6. Revenue Concentration (80/20 Analysis)

Revenue is concentrated in a small share of customers.

- The top customers by revenue contribute a large share of total revenue.
- A Pareto-style pattern holds: a minority of customers drives most of the revenue.
- The top 20% of customers (by count) contribute a large majority of revenue.

**Implication:** Focus retention and marketing on this high-value segment. Losing a few of these customers would have a noticeable impact on revenue.

---

## 7. Repeat vs One-Time Customer Analysis

- About 72% of customers place more than one order.
- Roughly 28% are one-time buyers.
- Repeat customers drive most of the revenue.

**Implication:** The business has a solid repeat base. The main opportunity is converting one-time buyers into repeat customers and reducing churn among high-value repeat customers.

---

## 8. Growth Analysis

**Year-over-year**

- 2010 revenue is much higher than 2009 (2009 only has December).
- 2011 revenue is about 4% lower than 2010.

**Interpretation**

- The 2011 decline is small but worth monitoring.
- Possible drivers: competition, pricing, marketing, or seasonality.
- Need more context (e.g. marketing spend, pricing changes) to draw firm conclusions.

---

## 9. Business Recommendations

1. **Protect high-value customers**  
   Identify the top customers by revenue and set up a retention program. Monitor churn and reach out before they stop buying.

2. **Convert one-time buyers**  
   Use email or targeted offers to encourage a second purchase. Test incentives and timing.

3. **Focus on top products**  
   Ensure strong stock and visibility for best sellers. Use them in promotions and bundles.

4. **Review 2011 performance**  
   Investigate why 2011 revenue dipped vs 2010. Check pricing, promotions, and external factors.

5. **Test international expansion**  
   EIRE, Netherlands, and Germany show potential. Run small tests before scaling.

6. **Use the dashboard**  
   Track revenue, orders, and repeat rate regularly. Set alerts for sudden changes.

---

## 10. Business Impact

**Customer retention**  
Knowing who the top customers are and how often they buy helps the company focus retention efforts. Instead of treating all customers the same, the business can prioritize outreach and offers for high-value customers who are at risk of churning.

**Revenue growth**  
The analysis shows where revenue comes from: top products, countries, and customer segments. The company can allocate stock and promotions to these areas. Converting more one-time buyers into repeat customers also supports growth.

**Marketing focus**  
Marketing can be directed at the segments that matter most. High-value customers get retention campaigns. One-time buyers get win-back offers. Geographic and product insights help decide where to spend budget.

**Customer segmentation**  
The data supports clear segments: high-value repeat, low-value repeat, and one-time buyers. Each segment can get different messaging and offers. This reduces wasted spend on broad, untargeted campaigns.

---

## 11. Final Conclusion

The analysis shows a business with a strong UK base, a healthy repeat customer rate, and clear revenue concentration in a small group of customers. The main risks are over-reliance on a few high-value customers and the 2011 revenue dip.

**Next steps**

- Prioritize retention of top customers.
- Run experiments to convert one-time buyers.
- Monitor monthly trends and year-over-year changes.
- Add more data (e.g. marketing, product costs) to refine recommendations.
