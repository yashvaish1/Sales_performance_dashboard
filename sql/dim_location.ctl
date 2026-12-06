OPTIONS (SKIP=1)
LOAD DATA CHARACTERSET UTF8
INFILE 'data/dim_location.csv'
TRUNCATE INTO TABLE dim_location
FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"' TRAILING NULLCOLS
(location_key, country, state, city, postal_code, region)
