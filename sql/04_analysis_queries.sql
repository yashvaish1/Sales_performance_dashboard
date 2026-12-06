-- 04_analysis_queries.sql : KPIs + business questions (joins, GROUP BY, window functions)
-- Run with F5 in SQL Developer; screenshot each result for the report.

-- Q1. Headline KPIs
SELECT ROUND(SUM(sales),2)                          AS total_sales,
       ROUND(SUM(profit),2)                         AS total_profit,
       ROUND(100*SUM(profit)/SUM(sales),2)          AS profit_margin_pct,
       COUNT(DISTINCT order_id)                     AS total_orders,
       ROUND(SUM(sales)/COUNT(DISTINCT order_id),2) AS avg_order_value,
       SUM(quantity)                                AS units_sold,
       COUNT(DISTINCT customer_id)                  AS customers
FROM fact_sales;

-- Q2. Top 10 products by sales (RANK)
SELECT product_name, category, ROUND(sales,2) AS sales, ROUND(profit,2) AS profit, sales_rank
FROM vw_product_rank WHERE sales_rank <= 10 ORDER BY sales_rank;

-- Q3. Monthly trend + running total + month-on-month growth (SUM OVER, LAG)
SELECT yr_month, ROUND(sales,2) AS sales,
       ROUND(SUM(sales) OVER (ORDER BY yr_month),2) AS running_total,
       ROUND(100*(sales - LAG(sales) OVER (ORDER BY yr_month))
             / NULLIF(LAG(sales) OVER (ORDER BY yr_month),0),2) AS mom_growth_pct
FROM vw_monthly_sales ORDER BY yr_month;

-- Q4. Region performance + share of total (RATIO_TO_REPORT)
SELECT l.region, ROUND(SUM(f.sales),2) AS sales, ROUND(SUM(f.profit),2) AS profit,
       ROUND(100*SUM(f.profit)/SUM(f.sales),1) AS margin_pct,
       ROUND(100*RATIO_TO_REPORT(SUM(f.sales)) OVER (),2) AS sales_share_pct
FROM fact_sales f JOIN dim_location l ON l.location_key = f.location_key
GROUP BY l.region ORDER BY sales DESC;

-- Q5. Year-over-year growth by category (LAG with PARTITION BY)
SELECT category, year, ROUND(sales,2) AS sales,
       ROUND(100*(sales - LAG(sales) OVER (PARTITION BY category ORDER BY year))
             / LAG(sales) OVER (PARTITION BY category ORDER BY year),2) AS yoy_pct
FROM (SELECT p.category, d.year, SUM(f.sales) AS sales
      FROM fact_sales f JOIN dim_product p ON p.product_key = f.product_key
                        JOIN dim_date d    ON d.date_key   = f.date_key
      GROUP BY p.category, d.year)
ORDER BY category, year;

-- Q6. Best-selling product in each region (ROW_NUMBER)
SELECT region, product_name, sales FROM (
  SELECT l.region, p.product_name, ROUND(SUM(f.sales),2) AS sales,
         ROW_NUMBER() OVER (PARTITION BY l.region ORDER BY SUM(f.sales) DESC) AS rn
  FROM fact_sales f JOIN dim_product p  ON p.product_key  = f.product_key
                    JOIN dim_location l ON l.location_key = f.location_key
  GROUP BY l.region, p.product_name)
WHERE rn = 1;

-- Q7. Discount band vs profit margin (CASE + GROUP BY)
SELECT CASE WHEN discount = 0 THEN '0%' WHEN discount <= 0.2 THEN '1-20%'
            WHEN discount <= 0.4 THEN '21-40%' ELSE '>40%' END AS discount_band,
       COUNT(*) AS lines, ROUND(SUM(sales),2) AS sales, ROUND(SUM(profit),2) AS profit,
       ROUND(100*SUM(profit)/SUM(sales),1) AS margin_pct
FROM fact_sales
GROUP BY CASE WHEN discount = 0 THEN '0%' WHEN discount <= 0.2 THEN '1-20%'
              WHEN discount <= 0.4 THEN '21-40%' ELSE '>40%' END
ORDER BY MIN(discount);

-- Q8. Top 10 customers (DENSE_RANK)
SELECT * FROM (
  SELECT c.customer_name, c.segment, ROUND(SUM(f.sales),2) AS sales,
         DENSE_RANK() OVER (ORDER BY SUM(f.sales) DESC) AS rnk
  FROM fact_sales f JOIN dim_customer c ON c.customer_id = f.customer_id
  GROUP BY c.customer_name, c.segment)
WHERE rnk <= 10 ORDER BY rnk;

-- Q9. Loss-making sub-categories (HAVING)
SELECT p.sub_category, ROUND(SUM(f.sales),2) AS sales, ROUND(SUM(f.profit),2) AS profit
FROM fact_sales f JOIN dim_product p ON p.product_key = f.product_key
GROUP BY p.sub_category HAVING SUM(f.profit) < 0 ORDER BY profit;
