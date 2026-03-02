-- =============================================================================
-- RETAIL ANALYTICS - ADVANCED SQL QUERIES
-- =============================================================================

-- -----------------------------------------------------------------------------
-- 1. Total Revenue
-- Business Purpose: KPI for overall business performance and financial health
-- -----------------------------------------------------------------------------
SELECT SUM(revenue) AS total_revenue
FROM retail_transactions;


-- -----------------------------------------------------------------------------
-- 2. Total Orders
-- Business Purpose: Measure transaction volume and business activity level
-- -----------------------------------------------------------------------------
SELECT COUNT(DISTINCT invoice) AS total_orders
FROM retail_transactions;


-- -----------------------------------------------------------------------------
-- 3. Monthly Revenue Trend
-- Business Purpose: Identify seasonal patterns and track revenue over time
-- -----------------------------------------------------------------------------
SELECT
    year,
    month,
    SUM(revenue) AS monthly_revenue,
    COUNT(DISTINCT invoice) AS order_count
FROM retail_transactions
GROUP BY year, month
ORDER BY year, month;


-- -----------------------------------------------------------------------------
-- 4. Top 10 Products by Revenue
-- Business Purpose: Identify best-selling products for inventory and marketing
-- -----------------------------------------------------------------------------
SELECT
    stockcode,
    description,
    SUM(revenue) AS total_revenue,
    SUM(quantity) AS total_quantity
FROM retail_transactions
WHERE description IS NOT NULL
GROUP BY stockcode, description
ORDER BY total_revenue DESC
LIMIT 10;


-- -----------------------------------------------------------------------------
-- 5. Revenue by Country
-- Business Purpose: Geographic performance analysis for market expansion
-- -----------------------------------------------------------------------------
SELECT
    country,
    SUM(revenue) AS total_revenue,
    COUNT(DISTINCT invoice) AS order_count,
    COUNT(DISTINCT customer_id) AS customer_count
FROM retail_transactions
WHERE country IS NOT NULL
GROUP BY country
ORDER BY total_revenue DESC;


-- -----------------------------------------------------------------------------
-- 6. Customer Lifetime Value (CLV)
-- Business Purpose: Identify high-value customers for retention and targeting
-- -----------------------------------------------------------------------------
SELECT
    customer_id,
    SUM(revenue) AS lifetime_value,
    COUNT(DISTINCT invoice) AS order_count,
    MIN(invoicedate) AS first_purchase,
    MAX(invoicedate) AS last_purchase
FROM retail_transactions
GROUP BY customer_id
ORDER BY lifetime_value DESC;


-- -----------------------------------------------------------------------------
-- 7. Running Total Revenue
-- Business Purpose: Cumulative revenue trend for growth visualization
-- -----------------------------------------------------------------------------
WITH ordered_transactions AS (
    SELECT
        invoicedate,
        revenue,
        SUM(revenue) OVER (ORDER BY invoicedate) AS running_total
    FROM retail_transactions
)
SELECT
    invoicedate,
    revenue,
    running_total
FROM ordered_transactions
ORDER BY invoicedate;


-- -----------------------------------------------------------------------------
-- 8. Rank Customers by Revenue
-- Business Purpose: Customer segmentation and tier-based loyalty programs
-- -----------------------------------------------------------------------------
WITH customer_revenue AS (
    SELECT
        customer_id,
        SUM(revenue) AS total_revenue
    FROM retail_transactions
    GROUP BY customer_id
)
SELECT
    customer_id,
    total_revenue,
    RANK() OVER (ORDER BY total_revenue DESC) AS revenue_rank
FROM customer_revenue
ORDER BY revenue_rank;


-- -----------------------------------------------------------------------------
-- 9. Top 20% Customers (Pareto 80/20 Analysis)
-- Business Purpose: Identify customers driving majority of revenue
-- -----------------------------------------------------------------------------
WITH customer_revenue AS (
    SELECT
        customer_id,
        SUM(revenue) AS total_revenue
    FROM retail_transactions
    GROUP BY customer_id
),
ranked AS (
    SELECT
        customer_id,
        total_revenue,
        SUM(total_revenue) OVER () AS grand_total,
        SUM(total_revenue) OVER (ORDER BY total_revenue DESC) AS running_total
    FROM customer_revenue
),
with_pct AS (
    SELECT
        customer_id,
        total_revenue,
        ROUND(100.0 * running_total / grand_total, 2) AS cumulative_pct
    FROM ranked
)
SELECT customer_id, total_revenue, cumulative_pct
FROM with_pct
WHERE cumulative_pct <= 20
ORDER BY total_revenue DESC;


-- -----------------------------------------------------------------------------
-- 10. Repeat Customer Rate
-- Business Purpose: Measure customer retention and loyalty
-- -----------------------------------------------------------------------------
WITH customer_orders AS (
    SELECT customer_id, COUNT(DISTINCT invoice) AS order_count
    FROM retail_transactions
    GROUP BY customer_id
),
repeat_customers AS (
    SELECT COUNT(*) AS cnt FROM customer_orders
    HAVING order_count > 1
)
SELECT
    SUM(CASE WHEN order_count > 1 THEN 1 ELSE 0 END) AS repeat_customers,
    COUNT(*) AS total_customers,
    ROUND(100.0 * SUM(CASE WHEN order_count > 1 THEN 1 ELSE 0 END) / COUNT(*), 2) AS repeat_customer_rate_pct
FROM customer_orders;


-- -----------------------------------------------------------------------------
-- 11. Average Order Value (AOV)
-- Business Purpose: Benchmark transaction size and upsell effectiveness
-- -----------------------------------------------------------------------------
SELECT
    ROUND(SUM(revenue) / COUNT(DISTINCT invoice), 2) AS avg_order_value,
    COUNT(DISTINCT invoice) AS total_orders,
    SUM(revenue) AS total_revenue
FROM retail_transactions;


-- -----------------------------------------------------------------------------
-- 12. Year-over-Year Growth
-- Business Purpose: Track annual performance and growth trajectory
-- -----------------------------------------------------------------------------
WITH yearly_revenue AS (
    SELECT
        year,
        SUM(revenue) AS total_revenue
    FROM retail_transactions
    GROUP BY year
),
with_prior AS (
    SELECT
        year,
        total_revenue,
        LAG(total_revenue) OVER (ORDER BY year) AS prior_year_revenue
    FROM yearly_revenue
)
SELECT
    year,
    total_revenue,
    prior_year_revenue,
    ROUND(100.0 * (total_revenue - prior_year_revenue) / prior_year_revenue, 2) AS yoy_growth_pct
FROM with_prior
WHERE prior_year_revenue IS NOT NULL
ORDER BY year;
