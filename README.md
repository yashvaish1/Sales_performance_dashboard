# Sales Performance Dashboard — Retail & E-commerce

An end-to-end data-analyst project. It takes the Kaggle Superstore retail sales CSV, cleans and tests it in Python, loads it into an Oracle SQL star schema, and presents it in a KPI dashboard with slicers and drill-down (Power BI + an HTML version). Row counts and total sales are reconciled at each stage: CSV, Oracle and Power BI.

**Tech:** Python (pandas) · Oracle Database 21c XE (SQL, window functions, SQL*Loader) · Power BI (DAX) · HTML/JS

---

## 1. Problem statement
A US office-supplies retailer (Superstore) sells Furniture, Office Supplies and Technology products to Consumer, Corporate and Home Office customers across 4 regions. Its order data for 2014–2017 sits in a flat CSV. Management needs one trusted dashboard that answers these questions:
1. How much are we selling and earning, and are we growing?
2. Which products, categories and regions drive sales and profit?
3. When do sales peak, and how do discounts affect profit?

## 2. KPI definitions
| KPI | Definition / formula |
|---|---|
| Total Sales | Σ Sales |
| Total Profit | Σ Profit |
| Profit Margin % | Total Profit ÷ Total Sales |
| Total Orders | COUNT(DISTINCT Order ID) |
| Average Order Value (AOV) | Total Sales ÷ Total Orders |
| Units Sold | Σ Quantity |
| YoY Growth % | (Sales this year − Sales last year) ÷ Sales last year |

## 3. Data source and verification approach
- **Source:** Kaggle *Superstore Dataset* (`data/Sample - Superstore.csv`), 9,994 rows × 21 columns, orders dated 2014-01-03 to 2017-12-30.
- **Verification:** row counts and total sales are reconciled at each stage: Kaggle CSV → clean data (Python) → Oracle tables (`sql/05_reconciliation.sql`) → Power BI cards. The target is a difference under 0.1%, and the result is 0.012%. See `reports/reconciliation_and_insights.md`.

## 4. Star schema (ER diagram)
![Star schema](docs/star_schema_er_diagram.png)

The same diagram as Mermaid code:
```mermaid
erDiagram
    DIM_DATE     ||--o{ FACT_SALES : "date_key"
    DIM_CUSTOMER ||--o{ FACT_SALES : "customer_id"
    DIM_PRODUCT  ||--o{ FACT_SALES : "product_key"
    DIM_LOCATION ||--o{ FACT_SALES : "location_key"
    FACT_SALES {
      number row_id PK
      varchar order_id
      number date_key FK
      date ship_date
      varchar ship_mode
      varchar customer_id FK
      number product_key FK
      number location_key FK
      number sales
      number quantity
      number discount
      number profit
      number ship_days
    }
    DIM_DATE {
      number date_key PK
      date full_date
      number year
      number quarter
      number month_no
      varchar month_name
    }
    DIM_CUSTOMER {
      varchar customer_id PK
      varchar customer_name
      varchar segment
    }
    DIM_PRODUCT {
      number product_key PK
      varchar product_id
      varchar product_name
      varchar category
      varchar sub_category
    }
    DIM_LOCATION {
      number location_key PK
      varchar country
      varchar state
      varchar city
      varchar postal_code
      varchar region
    }
```
**Design notes:** In the Kaggle data, 32 Product IDs are each shared by two different products, so `dim_product` uses a surrogate `product_key`. Customers order from more than one region, so geography is kept in its own `dim_location` instead of in the customer table.

## 5. Project structure
```
data/
  Sample - Superstore.csv      Kaggle source (unchanged)
  clean_sales.csv / .xlsx      cleaned data
  rejected_rows.csv            rows removed during cleaning, with the reason
  dim_*.csv, fact_sales.csv    star-schema tables for Oracle
  test/                        copy with injected errors + its cleaning output
scripts/
  00_make_test_data.py         injects known errors to test the cleaning
  01_clean_transform.py        cleaning + data-quality checks + star schema
  02_reconcile_and_insights.py reconciliation (CSV vs SQL) + insights
  03_build_dashboard.py        builds dashboard/sales_dashboard.html
sql/
  00_create_user.sql  01_ddl.sql  02_load_data.bat (+ *.ctl)  03_views.sql
  04_analysis_queries.sql  05_reconciliation.sql
notebooks/    Sales_Analysis.ipynb (cleaning + EDA + insights, with outputs)
charts/       7 PNG charts used in the report
excel/        Sales_Dashboard.xlsx (KPIs + charts driven by Year/Region dropdowns)
powerbi/      POWER_BI_GUIDE.md, Sales_Performance_Dashboard.pbix
dashboard/    sales_dashboard.html (interactive, open in any browser)
reports/      Final_Report.pdf  data_quality_report.md  test_cleaning_report.md
              reconciliation_and_insights.md  insights_summary.md
screenshots/  proof of each step
SAMJHO_NOTES.md  step-by-step notes (Hinglish) + 15 viva questions
```

## 6. How to run
**Python** (Python 3.10+):
```
pip install -r requirements.txt
run_all.bat
```
**Oracle 21c XE** (SQL Developer):
1. As SYSTEM, run `sql/00_create_user.sql`.
2. As `project_user`, run `sql/01_ddl.sql`.
3. From the project folder in cmd, run `sql\02_load_data.bat` (first put your password in the file).
4. Run `sql/03_views.sql`, then `sql/04_analysis_queries.sql`, then `sql/05_reconciliation.sql`.

**Power BI:** open `powerbi/Sales_Performance_Dashboard.pbix` (2 pages: Overview, Products and discounts). It loads the same star-schema CSVs that were loaded into Oracle. To rebuild it, follow `powerbi/POWER_BI_GUIDE.md`.
**Notebook:** `pip install notebook` → `jupyter notebook notebooks/Sales_Analysis.ipynb` (outputs are already saved, so it can also be viewed directly on GitHub).
**Excel:** open `excel/Sales_Dashboard.xlsx` and change the yellow Year / Region cells.

## 7. Data quality and test cases
The real Kaggle file is fairly clean: it has 1 duplicate row and 32 shared Product IDs. To prove the cleaning handles every test case in the brief, `00_make_test_data.py` injects known errors into a copy of the file. The cleaning script then has to find each one (`reports/test_cleaning_report.md`):

| Test case | Injected | Caught by cleaning | Action |
|---|---|---|---|
| Duplicate rows | 100 (+1 real) | 101 | Removed |
| Null region | 50 | 50 | Filled from state → region |
| Null customer ID | 20 | 20 | Recovered from customer name |
| Negative amounts | 30 | 30 | Rejected; Oracle `CHECK (sales > 0)` also blocks them |
| Date format errors | 200 wrong format + 5 unparseable | 205 detected; 200 parsed, 5 rejected | Fixed / rejected |
| Region text errors (case/spaces) | 80 | 80 | Trimmed + Title Case |
| Region slicer | — | Region = West gives $725,457.82 in SQL, Python, HTML and Power BI | Pass |

Results on the real data are in `reports/data_quality_report.md`.

## 8. Acceptance criteria
| Criterion | Result |
|---|---|
| Top 10 products correct | ✅ Python ranking = Oracle `RANK()` ranking |
| Monthly trend correct | ✅ All 48 months equal between Python and SQL |
| Total sales matches source within 0.1% | ✅ 0.012% (only difference is the 1 duplicate row removed) |
| At least 5 KPIs | ✅ 6 KPIs |
| At least 3 slicers | ✅ 4 slicers: Year, Region, Category, Segment |

## 9. Key insights
Full details are in `reports/insights_summary.md`.
1. Sales grew **+51%** from 2014 to 2017 ($484K → $733K).
2. **Q4 brings 38%** of yearly sales.
3. **Discounts above 20% turn sales into losses**: margin is 29.5% at 0% discount, −15.3% at 21–40% and −77.4% above 40%.
4. **Furniture earns only a 2% margin**; Tables and Bookcases lose money.
5. **West leads** with a 32% share and 14.9% margin; **Central has the weakest margin** at 7.9%.

## 10. Demo video and requirement checklist
- Demo video: **[add your YouTube / Drive link here]** (script: `docs/DEMO_VIDEO_SCRIPT.md`)
- Every requirement mapped to a file: [`REQUIREMENTS_CHECKLIST.md`](REQUIREMENTS_CHECKLIST.md)

## 11. Dashboard preview
![Sales by year](charts/01_sales_profit_by_year.png)
![Discount vs margin](charts/05_discount_vs_margin.png)

## 12. Author
Yash Vaish, HCL Career Shaper. Built with the help of AI tools (Claude) for code and documentation; every step was run and verified locally (Python, Oracle 21c XE, Power BI). Proof of each step is in `screenshots/`.

## 13. Skills demonstrated
pandas cleaning and data-quality testing · dimensional modelling (star schema, surrogate keys) · Oracle DDL, constraints, SQL*Loader · joins, GROUP BY, HAVING, CASE · window functions (`RANK`, `DENSE_RANK`, `ROW_NUMBER`, `LAG`, `SUM OVER`, `RATIO_TO_REPORT`) · DAX time intelligence · dashboard design · data reconciliation
