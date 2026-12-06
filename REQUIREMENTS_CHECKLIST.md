# Requirements Checklist — Project 1: Sales Performance Dashboard

Every requirement from the project list (Excel) is mapped to the file in this repo that meets it.
**Status:** ✅ done and verified · 🔲 to be done on your own PC (Oracle / Power BI / GitHub / video). Exact steps and expected numbers are given for each 🔲 item.

## A. Core focus (Python / Oracle SQL / Power BI)
| # | Requirement | Where it is met | Status |
|---|---|---|---|
| A1 | pandas cleaning | `scripts/01_clean_transform.py`, `notebooks/Sales_Analysis.ipynb` (section 4) | ✅ |
| A2 | Oracle tables | `sql/01_ddl.sql` (5 tables, PK/FK, CHECK constraints), run in Oracle 21c XE | ✅ |
| A3 | Joins | `sql/03_views.sql` (vw_sales_full: 4 joins), `sql/04_analysis_queries.sql` Q2–Q9 | ✅ |
| A4 | GROUP BY | `sql/04_analysis_queries.sql` Q3–Q9 | ✅ |
| A5 | Window functions | Q2 `RANK`, Q3 `SUM OVER` + `LAG`, Q4 `RATIO_TO_REPORT`, Q5 `LAG PARTITION BY`, Q6 `ROW_NUMBER`, Q8 `DENSE_RANK` | ✅ |
| A6 | Power BI KPI cards | 6 DAX measures → 6 KPI cards (`screenshots/12_powerbi_6_dax_measures.png`, `15_...png`) | ✅ |
| A7 | Power BI trend chart | Line & column chart, Year→Month drill-down (`screenshots/13_powerbi_kpis_and_monthly_trend.png`) | ✅ |
| A8 | Power BI regional charts | Sales by region bar chart (`screenshots/15_powerbi_dashboard_kpis_trend_region_category.png`) | ✅ |

## B. Data source and verification approach
| # | Requirement | Where it is met | Status |
|---|---|---|---|
| B1 | Kaggle retail sales CSV | `data/Sample - Superstore.csv` (Kaggle Superstore, 9,994 rows) | ✅ |
| B2 | Reconcile row counts: CSV ↔ Python | `reports/reconciliation_and_insights.md` §1 (9,994 → 9,993, 1 duplicate removed) | ✅ |
| B3 | Reconcile total sales: CSV ↔ Oracle | `sql/05_reconciliation.sql` → **9,993 rows, $2,296,919.49, diff 0.0122%** (`screenshots/07_oracle_views_and_reconciliation.txt`) | ✅ |
| B4 | Reconcile total sales: CSV ↔ Power BI | Total Sales card = **2.30M**, Profit 286.41K, Margin 12.47% (same as SQL) (`screenshots/15_...png`) | ✅ |

## C. Key test cases
| # | Test case | Evidence | Status |
|---|---|---|---|
| C1 | Null rows | `reports/test_cleaning_report.md`: 50 null regions filled, 20 null customer IDs recovered | ✅ |
| C2 | Duplicate rows | 1 real duplicate removed (`data/rejected_rows.csv`) + 100 injected duplicates caught | ✅ |
| C3 | Negative amounts | 30 injected caught and rejected; Oracle `CHECK (sales > 0)` in `01_ddl.sql` | ✅ |
| C4 | Date format errors | 205 injected caught (200 fixed, 5 rejected) | ✅ |
| C5 | Region slicer | Power BI Region = West → Sales 725.46K, Profit 108.42K, Margin 14.94% = SQL Q4 (`screenshots/17_powerbi_region_slicer_test_west.png`); also HTML + Excel | ✅ |

## D. Measurable acceptance criteria
| # | Criterion | Result | Status |
|---|---|---|---|
| D1 | Top 10 products correct | Python = SQL `RANK()` = Power BI Top N table, same 10 products and values (`screenshots/18_powerbi_page2_top10_products_discount.png`) | ✅ |
| D2 | Monthly trend correct | 48/48 months equal, Python vs SQL | ✅ |
| D3 | Total sales matches source within 0.1% | 0.0122% | ✅ |
| D4 | At least 5 KPIs | 6 (Sales, Profit, Margin %, Orders, AOV, Units) in HTML, Excel and Power BI guide | ✅ |
| D5 | At least 3 slicers | 4 (Year, Region, Category, Segment) in HTML + Power BI; 2 dropdowns in Excel | ✅ |

## E. Industry-grade deliverables
| # | Deliverable | File | Status |
|---|---|---|---|
| E1 | Problem statement and KPI definitions | `README.md` §1–2, `reports/Final_Report.pdf` §1 | ✅ |
| E2 | ER or star-schema diagram | `docs/star_schema_er_diagram.png` + Mermaid diagram in `README.md` §4 | ✅ |
| E3 | Python cleaning script / notebook | `scripts/*.py`, `notebooks/Sales_Analysis.ipynb` (commented, with outputs) | ✅ |
| E4 | Oracle SQL scripts: DDL | `sql/00_create_user.sql`, `sql/01_ddl.sql` | ✅ |
| E5 | Oracle SQL scripts: load | `sql/02_load_data.bat` + 5 `.ctl` SQL*Loader files | ✅ |
| E6 | Oracle SQL scripts: queries | `sql/04_analysis_queries.sql` (9 queries), `sql/05_reconciliation.sql` | ✅ |
| E7 | Oracle SQL scripts: views | `sql/03_views.sql` (3 views) | ✅ |
| E8 | Power BI dashboard (.pbix) with slicers and drill-down | `powerbi/Sales_Performance_Dashboard.pbix`: page 1 = 6 KPIs, 4 slicers, trend (Year→Month drill), region, category (Category→Sub-category→Product drill); page 2 = Top 10 table + discount vs margin (`screenshots/13`–`18`) | ✅ |
| E9 | Data-quality report | `reports/data_quality_report.md`, `reports/test_cleaning_report.md`, Final Report §4 | ✅ |
| E10 | Insights summary | `reports/insights_summary.md`, Final Report §6–8 | ✅ |
| E11 | README | `README.md` | ✅ |
| E12 | GitHub repository | Upload this folder (see below) | 🔲 |
| E13 | Demo video | Script in `docs/DEMO_VIDEO_SCRIPT.md` → record and add the link to README | 🔲 |

## Extras (beyond the brief)
Excel dashboard (`excel/Sales_Dashboard.xlsx`), interactive HTML dashboard (`dashboard/sales_dashboard.html`), 6-page Final Report PDF, 7 PNG charts, cleaned data in `.csv` and `.xlsx`, `SAMJHO_NOTES.md` with 15 viva Q&A, and a one-click pipeline (`run_all.bat`).

## Remaining 🔲 items — order to do them
1. Oracle: run `00` → `01` → `02_load_data.bat` → `03` → `04` → `05`, and screenshot each result into `screenshots/`.
2. Power BI: build the `.pbix` from the guide and screenshot the full page plus the Region = West filter.
3. Record the demo video and upload it (unlisted).
4. Add the video link to README (Demo section), then upload the repo to GitHub.
