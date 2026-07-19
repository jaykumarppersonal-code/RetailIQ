SELECT COUNT(*) 
FROM retail_orders;

SELECT *
FROM retail_orders
LIMIT 5;


#1
SELECT
    region,
    SUM(profit) AS total_profit
FROM retail_orders
GROUP BY region
ORDER BY total_profit DESC;

#2
SELECT
    category,
    SUM(profit) AS total_profit
FROM retail_orders
GROUP BY category
ORDER BY total_profit DESC;

#3
SELECT
    category,
    sub_category,
    SUM(profit) AS total_profit
FROM retail_orders
GROUP BY category, sub_category
ORDER BY total_profit DESC;

#4
SELECT
    discount,
    ROUND(AVG(profit)::numeric, 2) AS avg_profit,
    COUNT(*) AS number_of_orders
FROM retail_orders
GROUP BY discount
ORDER BY discount;

#5
SELECT
    sub_category,
    ROUND(AVG(discount)::numeric, 2) AS avg_discount,
    ROUND(SUM(profit)::numeric, 2) AS total_profit
FROM retail_orders
GROUP BY sub_category
ORDER BY avg_discount DESC;

#6
SELECT
    customer_name,
    ROUND(SUM(profit)::numeric, 2) AS total_profit
FROM retail_orders
GROUP BY customer_name
ORDER BY total_profit DESC
LIMIT 10;

#7 
SELECT
    DATE_TRUNC('month', order_date) AS month,
    ROUND(SUM(sales)::numeric, 2) AS total_sales,
    ROUND(SUM(profit)::numeric, 2) AS total_profit
FROM retail_orders
GROUP BY month
ORDER BY month;