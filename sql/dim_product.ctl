OPTIONS (SKIP=1)
LOAD DATA CHARACTERSET UTF8
INFILE 'data/dim_product.csv'
TRUNCATE INTO TABLE dim_product
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"' TRAILING NULLCOLS
(product_key, product_id, product_name CHAR(200), category, sub_category)
