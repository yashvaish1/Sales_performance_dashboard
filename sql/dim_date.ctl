OPTIONS (SKIP=1)
LOAD DATA
INFILE 'data/dim_date.csv'
TRUNCATE INTO TABLE dim_date
FIELDS TERMINATED BY ',' TRAILING NULLCOLS
(date_key, full_date DATE "YYYY-MM-DD", year, quarter, month_no, month_name, weekday)
