OPTIONS (SKIP=1)
LOAD DATA CHARACTERSET UTF8
INFILE 'data/fact_sales.csv'
TRUNCATE INTO TABLE fact_sales
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"' TRAILING NULLCOLS
(row_id, order_id, date_key, ship_date DATE "YYYY-MM-DD", ship_mode, customer_id, product_key,
 location_key, sales, quantity, discount, profit, ship_days)
