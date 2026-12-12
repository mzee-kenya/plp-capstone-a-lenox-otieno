-- RetailPulse SQL analysis. Tables are created by notebook 01_cleaning.ipynb.
-- Grain: sales_lines = one positive-sales invoice line; customers = one pseudonymous customer.
-- Query 1: Monthly sales trend and order value.
SELECT invoice_month, ROUND(SUM(revenue_gbp), 2) AS revenue_gbp,
       COUNT(DISTINCT invoice) AS orders,
       ROUND(SUM(revenue_gbp) / NULLIF(COUNT(DISTINCT invoice),0), 2) AS avg_order_value
FROM sales_lines
GROUP BY invoice_month
ORDER BY invoice_month;

-- Query 2: Product contribution (JOIN to product dimension).
SELECT p.stock_code, p.description, SUM(s.quantity) AS units_sold,
       ROUND(SUM(s.revenue_gbp), 2) AS revenue_gbp
FROM sales_lines s
JOIN products p ON s.stock_code = p.stock_code
GROUP BY p.stock_code, p.description
ORDER BY revenue_gbp DESC
LIMIT 20;

-- Query 3: Countries with meaningful sales (GROUP BY + HAVING).
SELECT country, COUNT(DISTINCT invoice) AS orders,
       ROUND(SUM(revenue_gbp), 2) AS revenue_gbp
FROM sales_lines
GROUP BY country
HAVING COUNT(DISTINCT invoice) >= 20
ORDER BY revenue_gbp DESC;

-- Query 4: Monthly revenue ranking using a window function.
WITH monthly AS (
  SELECT invoice_month, SUM(revenue_gbp) AS revenue_gbp
  FROM sales_lines GROUP BY invoice_month
)
SELECT invoice_month, ROUND(revenue_gbp,2) AS revenue_gbp,
       ROUND(LAG(revenue_gbp) OVER (ORDER BY invoice_month),2) AS prior_month_revenue,
       ROUND(100.0 * (revenue_gbp - LAG(revenue_gbp) OVER (ORDER BY invoice_month))
             / NULLIF(LAG(revenue_gbp) OVER (ORDER BY invoice_month),0),2) AS mom_growth_pct
FROM monthly ORDER BY invoice_month;

-- Query 5: Customer RFM segment performance (JOIN).
SELECT rfm_segment, COUNT(*) AS customers,
       ROUND(AVG(monetary_gbp),2) AS avg_customer_revenue,
       ROUND(SUM(monetary_gbp),2) AS segment_revenue
FROM customer_rfm
GROUP BY rfm_segment
ORDER BY segment_revenue DESC;

-- Query 6: Top customers by monetary value (pseudonymous keys only).
SELECT customer_key, recency_days, frequency_orders, ROUND(monetary_gbp,2) AS monetary_gbp,
       rfm_segment
FROM customer_rfm
ORDER BY monetary_gbp DESC
LIMIT 25;

-- Query 7: Revenue concentration by country.
WITH country_sales AS (
  SELECT country, SUM(revenue_gbp) AS revenue_gbp
  FROM sales_lines GROUP BY country
)
SELECT country, ROUND(revenue_gbp,2) AS revenue_gbp,
       ROUND(100.0 * revenue_gbp / SUM(revenue_gbp) OVER (),2) AS revenue_share_pct
FROM country_sales ORDER BY revenue_gbp DESC;
