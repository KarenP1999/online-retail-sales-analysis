-- =====================================================
-- Online Retail Sales Analysis — SQL Portfolio Queries
-- Tables: customers, products, orders_clean
-- =====================================================

-- 1. Total sales, profit and profit margin overall
SELECT
    ROUND(SUM(sales), 2)  AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(SUM(profit) * 100.0 / SUM(sales), 2) AS profit_margin_pct
FROM orders_clean;

-- 2. Monthly sales & profit trend
SELECT
    order_month,
    ROUND(SUM(sales), 2)  AS monthly_sales,
    ROUND(SUM(profit), 2) AS monthly_profit
FROM orders_clean
GROUP BY order_month
ORDER BY order_month;

-- 3. Top 10 best-selling products by revenue
SELECT
    product_name,
    category,
    SUM(quantity)          AS units_sold,
    ROUND(SUM(sales), 2)   AS total_sales,
    ROUND(SUM(profit), 2)  AS total_profit
FROM orders_clean
GROUP BY product_name, category
ORDER BY total_sales DESC
LIMIT 10;

-- 4. Sales performance by region and segment
SELECT
    region,
    segment,
    COUNT(DISTINCT order_id) AS num_orders,
    ROUND(SUM(sales), 2)     AS total_sales,
    ROUND(AVG(sales), 2)     AS avg_order_value
FROM orders_clean
GROUP BY region, segment
ORDER BY total_sales DESC;

-- 5. Customers ranked by lifetime value (top 10)
SELECT
    c.customer_id,
    c.customer_name,
    c.region,
    COUNT(DISTINCT o.order_id) AS num_orders,
    ROUND(SUM(o.sales), 2)     AS lifetime_value
FROM orders_clean o
JOIN customers c ON o.customer_id = c.customer_id
GROUP BY c.customer_id, c.customer_name, c.region
ORDER BY lifetime_value DESC
LIMIT 10;

-- 6. Average shipping time by category
SELECT
    category,
    ROUND(AVG(ship_days), 1) AS avg_ship_days
FROM orders_clean
GROUP BY category
ORDER BY avg_ship_days DESC;

-- 7. Impact of discount level on profit margin
SELECT
    discount,
    COUNT(*)                              AS num_orders,
    ROUND(AVG(profit / NULLIF(sales,0)) * 100, 2) AS avg_profit_margin_pct
FROM orders_clean
GROUP BY discount
ORDER BY discount;

-- 8. Month-over-month sales growth rate
WITH monthly AS (
    SELECT order_month, SUM(sales) AS sales
    FROM orders_clean
    GROUP BY order_month
)
SELECT
    order_month,
    sales,
    ROUND(
        (sales - LAG(sales) OVER (ORDER BY order_month))
        / LAG(sales) OVER (ORDER BY order_month) * 100, 2
    ) AS mom_growth_pct
FROM monthly
ORDER BY order_month;
