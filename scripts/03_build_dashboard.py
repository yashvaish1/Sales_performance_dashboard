"""Step 3: Export clean data as compact JSON into the HTML dashboard
(dashboard/template.html -> dashboard/sales_dashboard.html). Open it in any browser.
Run:  python scripts/03_build_dashboard.py
"""
import json
import pandas as pd

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
df["disc_band"] = pd.cut(df["discount"], [-1, 0, 0.2, 0.4, 1], labels=False)
dims = {c: sorted(df[c].unique().tolist()) for c in ["region", "segment", "category", "sub_category", "product_name"]}
dims["disc_band"] = ["0%", "1-20%", "21-40%", ">40%"]
dims["years"] = sorted(df.order_date.dt.year.unique().tolist())
idx = {c: {v: i for i, v in enumerate(dims[c])} for c in ["region", "segment", "category", "sub_category", "product_name"]}
orders = {o: i for i, o in enumerate(df.order_id.unique())}
rows = [[int(r.order_date.strftime("%y%m")), idx["region"][r.region], idx["segment"][r.segment],
         idx["category"][r.category], idx["sub_category"][r.sub_category], idx["product_name"][r.product_name],
         orders[r.order_id], round(r.sales, 2), round(r.profit, 2), int(r.quantity), int(r.disc_band)]
        for r in df.itertuples()]
payload = json.dumps({"dims": dims, "rows": rows}, separators=(",", ":"))
html = open("dashboard/template.html", encoding="utf-8").read().replace("/*__DATA__*/null", payload)
open("dashboard/sales_dashboard.html", "w", encoding="utf-8").write(html)
print(f"dashboard/sales_dashboard.html written ({len(html)/1024:.0f} KB, {len(rows):,} rows)")
