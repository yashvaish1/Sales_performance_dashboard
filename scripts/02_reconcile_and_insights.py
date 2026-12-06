"""Step 2: Load the star schema into SQLite (stand-in for Oracle), run the SQL
logic, and reconcile: Kaggle source CSV vs clean data vs SQL (must be < 0.1%).
Also writes the business insights.  (Re-run the same checks in Oracle with
sql/05_reconciliation.sql and in Power BI cards.)
Run:  python scripts/02_reconcile_and_insights.py
"""
import sqlite3
import pandas as pd
from common import SOURCE, ENCODING

con = sqlite3.connect(":memory:")
for t in ["dim_customer", "dim_product", "dim_location", "dim_date", "fact_sales"]:
    pd.read_csv(f"data/{t}.csv").to_sql(t, con, index=False)
q = lambda sql: pd.read_sql(sql, con)
md = lambda d: d.astype({c: str for c in d.columns if c in ("year", "lines", "orders", "rnk")}).to_markdown(index=False, floatfmt=",.2f")
src = pd.read_csv(SOURCE, encoding=ENCODING)
clean = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
s = q("SELECT COUNT(*) n, COUNT(DISTINCT order_id) o, SUM(sales) s, SUM(profit) p, SUM(quantity) u FROM fact_sales").iloc[0]

out = ["# Reconciliation & Insights\n", "## 1. Reconciliation: Kaggle source vs clean (Python) vs SQL\n",
       "| Metric | Kaggle source CSV | Clean data (Python) | SQL star schema | Source vs SQL diff % | Pass (<0.1%) |",
       "|---|---|---|---|---|---|"]
ok_all = True
for name, a, b, c in [("Order lines", len(src), len(clean), s.n), ("Orders", src["Order ID"].nunique(), clean.order_id.nunique(), s.o),
                      ("Total sales", src.Sales.sum(), clean.sales.sum(), s.s), ("Total profit", src.Profit.sum(), clean.profit.sum(), s.p),
                      ("Units", src.Quantity.sum(), clean.quantity.sum(), s.u)]:
    diff = abs(a - c) / abs(a) * 100; ok = diff < 0.1 and abs(b - c) < 0.01; ok_all &= ok
    out.append(f"| {name} | {a:,.2f} | {b:,.2f} | {c:,.2f} | {diff:.4f} | {'PASS' if ok else 'FAIL'} |")
out.append("\nThe tiny source-vs-clean difference is the 1 duplicate row removed during cleaning (documented in the data-quality report).\n")

py_top = clean.groupby("product_name").sales.sum().nlargest(10).index.tolist()
top_sql = q("""SELECT product_name, category, ROUND(SUM(f.sales),2) sales, ROUND(SUM(f.profit),2) profit,
             RANK() OVER (ORDER BY SUM(f.sales) DESC) rnk FROM fact_sales f JOIN dim_product p USING(product_key)
             GROUP BY product_name, category ORDER BY rnk LIMIT 10""")
t1 = py_top == top_sql.product_name.tolist()
py_m = clean.groupby(clean.order_date.dt.strftime("%Y-%m")).sales.sum().round(2)
sql_m = q("""SELECT substr(d.full_date,1,7) ym, ROUND(SUM(f.sales),2) s FROM fact_sales f JOIN dim_date d USING(date_key)
            GROUP BY ym ORDER BY ym""").set_index("ym").s
t2 = (py_m - sql_m).abs().max() < 0.05
out += ["| Check | Result |", "|---|---|", f"| Top 10 products: Python order = SQL RANK() order | {'PASS' if t1 else 'FAIL'} |",
        f"| Monthly trend: all {len(sql_m)} months equal (Python vs SQL) | {'PASS' if t2 else 'FAIL'} |",
        f"\n**Overall: {'ALL CHECKS PASSED' if ok_all and t1 and t2 else 'CHECK FAILURES'}**\n"]

region = q("""SELECT l.region, ROUND(SUM(sales),2) sales, ROUND(SUM(profit),2) profit, ROUND(100.0*SUM(profit)/SUM(sales),1) margin_pct,
              ROUND(100.0*SUM(sales)/(SELECT SUM(sales) FROM fact_sales),1) share_pct FROM fact_sales f JOIN dim_location l USING(location_key)
              GROUP BY l.region ORDER BY sales DESC""")
yoy = q("""SELECT category, year, ROUND(s,2) sales, ROUND(100.0*(s-LAG(s) OVER (PARTITION BY category ORDER BY year))
           /LAG(s) OVER (PARTITION BY category ORDER BY year),1) yoy_pct, ROUND(100.0*pr/s,1) margin_pct
           FROM (SELECT p.category, d.year, SUM(f.sales) s, SUM(f.profit) pr FROM fact_sales f JOIN dim_product p USING(product_key)
           JOIN dim_date d USING(date_key) GROUP BY 1,2) ORDER BY category, year""")
year = q("""SELECT year, ROUND(SUM(sales),2) sales, ROUND(SUM(profit),2) profit, COUNT(DISTINCT order_id) orders
            FROM fact_sales JOIN dim_date USING(date_key) GROUP BY year""")
disc = q("""SELECT CASE WHEN discount=0 THEN '0%' WHEN discount<=0.2 THEN '1-20%' WHEN discount<=0.4 THEN '21-40%' ELSE '>40%' END band,
            COUNT(*) lines, ROUND(SUM(sales),2) sales, ROUND(SUM(profit),2) profit, ROUND(100.0*SUM(profit)/SUM(sales),1) margin_pct
            FROM fact_sales GROUP BY band ORDER BY MIN(discount)""")
subloss = q("""SELECT p.sub_category, ROUND(SUM(sales),2) sales, ROUND(SUM(profit),2) profit FROM fact_sales f
               JOIN dim_product p USING(product_key) GROUP BY 1 HAVING SUM(profit)<0 ORDER BY profit""")
q4 = clean[clean.order_date.dt.quarter == 4].sales.sum() / clean.sales.sum() * 100
out += ["## 2. Headline KPIs\n",
        f"- Total sales: ${s.s:,.0f} | Profit: ${s.p:,.0f} | Margin: {100*s.p/s.s:.1f}%",
        f"- Orders: {int(s.o):,} | Avg order value: ${s.s/s.o:,.2f} | Units: {int(s.u):,} | Customers: {clean.customer_id.nunique()}\n",
        "## 3. Sales by year\n", md(year), "", "## 4. Top 10 products by sales\n", md(top_sql), "",
        "## 5. Region performance\n", md(region), "", "## 6. Category year-over-year\n", md(yoy), "",
        "## 7. Discount band vs margin\n", md(disc), "", "## 8. Loss-making sub-categories\n", md(subloss), "",
        f"## 9. Seasonality\n\n- Q4 (Oct-Dec) = **{q4:.1f}%** of all sales."]
open("reports/reconciliation_and_insights.md", "w").write("\n".join(out) + "\n")
print("\n".join(out))
