# Power BI build guide → `powerbi/Sales_Performance_Dashboard.pbix`

Reference design: open `dashboard/sales_dashboard.html` in a browser and build the same page.

## 1. Get data
**Used in this project:** the CSV option below. Power BI loads the same 5 star-schema CSVs that were loaded into Oracle with SQL*Loader, so the numbers are identical (Total Sales 2,296,919.49 in Python, Oracle and Power BI).

- **Oracle (needs the Oracle client for Power BI):** Home → Get Data → *Oracle database* → Server `localhost:1521/XEPDB1` → Import → sign in as `project_user` → tick `DIM_CUSTOMER, DIM_PRODUCT, DIM_LOCATION, DIM_DATE, FACT_SALES` → Load.
- **CSV (used here):** Get Data → Text/CSV → load the 5 files from `data/` (`dim_*.csv`, `fact_sales.csv`).

## 2. Model view (star schema) — drag to create these relationships
| From (many side) | To (one side) |
|---|---|
| FACT_SALES[DATE_KEY] | DIM_DATE[DATE_KEY] |
| FACT_SALES[CUSTOMER_ID] | DIM_CUSTOMER[CUSTOMER_ID] |
| FACT_SALES[PRODUCT_KEY] | DIM_PRODUCT[PRODUCT_KEY] |
| FACT_SALES[LOCATION_KEY] | DIM_LOCATION[LOCATION_KEY] |

- DIM_DATE → Table tools → **Mark as date table** → column FULL_DATE.
- DIM_DATE[MONTH_NAME] → Column tools → **Sort by column** → MONTH_NO.
- Create a hierarchy in DIM_DATE: YEAR → QUARTER → MONTH_NAME (for drill-down).
- Create a hierarchy in DIM_PRODUCT: CATEGORY → SUB_CATEGORY → PRODUCT_NAME.

## 3. DAX measures (Home → New measure; one at a time). Table: FACT_SALES
```DAX
Total Sales = SUM ( FACT_SALES[SALES] )
Total Profit = SUM ( FACT_SALES[PROFIT] )
Profit Margin % = DIVIDE ( [Total Profit], [Total Sales] )
Total Orders = DISTINCTCOUNT ( FACT_SALES[ORDER_ID] )
Avg Order Value = DIVIDE ( [Total Sales], [Total Orders] )
Units Sold = SUM ( FACT_SALES[QUANTITY] )
Sales LY = CALCULATE ( [Total Sales], SAMEPERIODLASTYEAR ( DIM_DATE[FULL_DATE] ) )
YoY Growth % = DIVIDE ( [Total Sales] - [Sales LY], [Sales LY] )
Product Rank = RANKX ( ALL ( DIM_PRODUCT[PRODUCT_NAME] ), [Total Sales], , DESC, DENSE )
```
Format: Profit Margin % and YoY Growth % → Percentage; sales measures → Currency ($), 0 decimals.

## 4. Visuals (one report page)
| Visual | Settings |
|---|---|
| 6 **Card** visuals | Total Sales, Total Profit, Profit Margin %, Total Orders, Avg Order Value, Units Sold |
| 4 **Slicers** (dropdown style) | DIM_DATE[YEAR], DIM_LOCATION[REGION], DIM_PRODUCT[CATEGORY], DIM_CUSTOMER[SEGMENT] |
| **Line and clustered column chart** | X-axis: date hierarchy (Year→Quarter→Month), Column: Total Sales, Line: Total Profit. Turn on drill-down (↓ arrow). |
| **Clustered bar** — Sales by region | Y: DIM_LOCATION[REGION], X: Total Sales |
| **Clustered bar** — Sales by category, **drill-down** | Y: product hierarchy (Category→Sub-Category→Product), X: Total Sales, Tooltip: Profit Margin % |
| **Table** — Top 10 products | PRODUCT_NAME, CATEGORY, Total Sales, Profit Margin % → Filters pane → PRODUCT_NAME → Filter type *Top N* → Top 10 by Total Sales |
| **Filled map** (optional) | Location: DIM_LOCATION[STATE], Color saturation: Total Profit |
| **Column chart** — Discount vs margin | X: FACT_SALES[DISCOUNT], Y: Profit Margin % |

Title the page **Sales Performance Dashboard**, then File → Save As → `powerbi/Sales_Performance_Dashboard.pbix`.

## 5. Acceptance checks (take screenshots for the report)
- Card **Total Sales = $2,296,919.49** → same as `reports/data_quality_report.md` and Oracle `05_reconciliation.sql` (Kaggle source $2,297,200.86 → diff 0.012% < 0.1%).
- Top 10 table = same order as `reports/reconciliation_and_insights.md` section 4.
- Select Region = West in the slicer → Total Sales = **$725,457.82** (matches SQL Q4).
- 6 KPIs (≥5 ✔), 4 slicers (≥3 ✔), drill-down on date and product ✔.
