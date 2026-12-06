-- 05_reconciliation.sql : must match reports/data_quality_report.md (Control totals)
-- Expected: order_lines 9,993 | orders 5,009 | total_sales 2,296,919.49 | total_profit 286,409.08
SELECT COUNT(*) AS order_lines, COUNT(DISTINCT order_id) AS orders,
       ROUND(SUM(sales),2) AS total_sales, ROUND(SUM(profit),2) AS total_profit,
       ROUND(100*ABS(SUM(sales) - 2297200.86)/2297200.86, 4) AS diff_vs_kaggle_source_pct  -- must be < 0.1
FROM fact_sales;

-- Row counts per table (compare with CSV row counts)
SELECT 'dim_customer' t, COUNT(*) n FROM dim_customer UNION ALL
SELECT 'dim_product', COUNT(*) FROM dim_product UNION ALL
SELECT 'dim_location', COUNT(*) FROM dim_location UNION ALL
SELECT 'dim_date', COUNT(*) FROM dim_date UNION ALL
SELECT 'fact_sales', COUNT(*) FROM fact_sales;
