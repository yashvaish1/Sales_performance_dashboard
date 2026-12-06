-- 03_views.sql : reporting views (Power BI can connect to these)
CREATE OR REPLACE VIEW vw_sales_full AS
SELECT f.row_id, f.order_id, d.full_date AS order_date, d.year, d.quarter, d.month_no, d.month_name,
       f.ship_date, f.ship_mode, f.ship_days,
       c.customer_id, c.customer_name, c.segment,
       l.region, l.state, l.city,
       p.product_id, p.product_name, p.category, p.sub_category,
       f.sales, f.quantity, f.discount, f.profit
FROM   fact_sales f
JOIN   dim_date     d ON d.date_key     = f.date_key
JOIN   dim_customer c ON c.customer_id  = f.customer_id
JOIN   dim_location l ON l.location_key = f.location_key
JOIN   dim_product  p ON p.product_key  = f.product_key;

CREATE OR REPLACE VIEW vw_monthly_sales AS
SELECT d.year, d.month_no, TO_CHAR(d.full_date,'YYYY-MM') AS yr_month,
       SUM(f.sales) AS sales, SUM(f.profit) AS profit, COUNT(DISTINCT f.order_id) AS orders
FROM   fact_sales f JOIN dim_date d ON d.date_key = f.date_key
GROUP  BY d.year, d.month_no, TO_CHAR(d.full_date,'YYYY-MM');

CREATE OR REPLACE VIEW vw_product_rank AS
SELECT p.product_name, p.category, SUM(f.sales) AS sales, SUM(f.profit) AS profit,
       RANK() OVER (ORDER BY SUM(f.sales) DESC) AS sales_rank
FROM   fact_sales f JOIN dim_product p ON p.product_key = f.product_key
GROUP  BY p.product_name, p.category;
