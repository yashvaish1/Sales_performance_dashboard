-- 01_ddl.sql : Star schema for Sales Performance Dashboard (Oracle 21c XE)
-- Source: Kaggle "Superstore Dataset" (9,994 rows, 2014-2017), cleaned by scripts/01_clean_transform.py
-- Run as your project user in SQL Developer (F5 = Run Script).
BEGIN
  FOR t IN (SELECT table_name FROM user_tables
            WHERE table_name IN ('FACT_SALES','DIM_CUSTOMER','DIM_PRODUCT','DIM_LOCATION','DIM_DATE')) LOOP
    EXECUTE IMMEDIATE 'DROP TABLE ' || t.table_name || ' CASCADE CONSTRAINTS PURGE';
  END LOOP;
END;
/

CREATE TABLE dim_customer (
  customer_id    VARCHAR2(10)  PRIMARY KEY,
  customer_name  VARCHAR2(60)  NOT NULL,
  segment        VARCHAR2(20)  CHECK (segment IN ('Consumer','Corporate','Home Office'))
);

CREATE TABLE dim_product (
  product_key    NUMBER        PRIMARY KEY,          -- surrogate key (Product ID is not unique in Kaggle data)
  product_id     VARCHAR2(20)  NOT NULL,
  product_name   VARCHAR2(200) NOT NULL,
  category       VARCHAR2(30)  NOT NULL,
  sub_category   VARCHAR2(30),
  CONSTRAINT uq_product UNIQUE (product_id, product_name)
);

CREATE TABLE dim_location (
  location_key   NUMBER        PRIMARY KEY,
  country        VARCHAR2(30),
  state          VARCHAR2(30)  NOT NULL,
  city           VARCHAR2(40)  NOT NULL,
  postal_code    VARCHAR2(10),
  region         VARCHAR2(10)  CHECK (region IN ('Central','East','South','West'))
);

CREATE TABLE dim_date (
  date_key    NUMBER(8)  PRIMARY KEY,     -- YYYYMMDD
  full_date   DATE       NOT NULL,
  year        NUMBER(4),
  quarter     NUMBER(1),
  month_no    NUMBER(2),
  month_name  VARCHAR2(3),
  weekday     VARCHAR2(3)
);

CREATE TABLE fact_sales (
  row_id        NUMBER        PRIMARY KEY,
  order_id      VARCHAR2(20)  NOT NULL,
  date_key      NUMBER(8)     NOT NULL REFERENCES dim_date(date_key),
  ship_date     DATE,
  ship_mode     VARCHAR2(20),
  customer_id   VARCHAR2(10)  NOT NULL REFERENCES dim_customer(customer_id),
  product_key   NUMBER        NOT NULL REFERENCES dim_product(product_key),
  location_key  NUMBER        NOT NULL REFERENCES dim_location(location_key),
  sales         NUMBER(12,4)  CHECK (sales > 0),            -- negative amounts blocked
  quantity      NUMBER(5)     CHECK (quantity > 0),
  discount      NUMBER(4,2)   CHECK (discount BETWEEN 0 AND 0.8),
  profit        NUMBER(12,4),
  ship_days     NUMBER(3)
);

CREATE INDEX ix_fact_date     ON fact_sales(date_key);
CREATE INDEX ix_fact_product  ON fact_sales(product_key);
CREATE INDEX ix_fact_customer ON fact_sales(customer_id);
CREATE INDEX ix_fact_location ON fact_sales(location_key);
