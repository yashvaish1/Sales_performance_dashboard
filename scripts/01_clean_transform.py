"""Step 1: Clean the Kaggle Superstore CSV, log every data-quality check,
and build star-schema tables for Oracle / Power BI.

Run on real data:        python scripts/01_clean_transform.py
Run on the test file:    python scripts/01_clean_transform.py --test
  (--test uses data/test/raw_with_injected_errors.csv made by
   scripts/00_make_test_data.py and writes to data/test/ only)
"""
import sys
import pandas as pd
from common import SOURCE, ENCODING, COLS

TEST = "--test" in sys.argv
RAW = "data/test/raw_with_injected_errors.csv" if TEST else SOURCE
OUT = "data/test/" if TEST else "data/"
REPORT = "reports/test_cleaning_report.md" if TEST else "reports/data_quality_report.md"

df = pd.read_csv(RAW, encoding=ENCODING, dtype=str).rename(columns=COLS)
start_rows = len(df)
dq, rejected = [], []          # dq rows: (check, rows_affected, action)

# 1. trim spaces + standard case in text columns
for c in df.columns:
    df[c] = df[c].str.strip()
bad_case = (df["region"].notna() & (df["region"] != df["region"].str.title())).sum()
df["region"] = df["region"].str.title()
dq.append(("Region text with extra spaces / wrong case", int(bad_case), "Trimmed + Title Case"))

# 2. duplicate rows (same order line, Row ID ignored because it is just a counter)
key_cols = [c for c in df.columns if c != "row_id"]
d = df.duplicated(subset=key_cols)
rejected.append(df[d].assign(reject_reason="Duplicate order line"))
dq.append(("Duplicate rows (all columns except Row ID)", int(d.sum()), "Removed, first copy kept"))
df = df[~d]

# 3. dates: source format is M/D/YYYY; also accept YYYY-MM-DD and DD-MM-YYYY
def parse_date(s):
    for fmt in ("%m/%d/%Y", "%Y-%m-%d", "%d-%m-%Y"):
        v = pd.to_datetime(s, format=fmt, errors="coerce")
        if pd.notna(v):
            return v
    return pd.NaT
std = df["order_date"].str.match(r"^\d{1,2}/\d{1,2}/\d{4}$", na=False)
dq.append(("order_date not in source format M/D/YYYY", int((~std).sum()), "Parsed YYYY-MM-DD / DD-MM-YYYY"))
df["order_date"] = df["order_date"].map(parse_date)
df["ship_date"] = df["ship_date"].map(parse_date)
bad = df["order_date"].isna()
rejected.append(df[bad].assign(reject_reason="Unparseable order_date"))
dq.append(("Unparseable / missing order_date", int(bad.sum()), "Rejected"))
df = df[~bad]

# 4. numbers
for c in ["sales", "discount", "profit"]:
    df[c] = pd.to_numeric(df[c], errors="coerce")
df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
bad = df[["sales", "quantity", "discount", "profit"]].isna().any(axis=1)
rejected.append(df[bad].assign(reject_reason="Non-numeric amount"))
dq.append(("Missing / non-numeric sales, quantity, discount or profit", int(bad.sum()), "Rejected"))
df = df[~bad]
df["quantity"] = df["quantity"].astype(int)

# 5. negative or zero amounts
bad = (df["sales"] <= 0) | (df["quantity"] <= 0)
rejected.append(df[bad].assign(reject_reason="Negative/zero sales or quantity"))
dq.append(("Negative or zero sales / quantity", int(bad.sum()), "Rejected"))
df = df[~bad]
bad_disc = ((df["discount"] < 0) | (df["discount"] > 0.8)).sum()
dq.append(("Discount outside 0-80%", int(bad_disc), "Checked (0 expected)"))
dq.append(("Negative profit (loss-making lines)", int((df["profit"] < 0).sum()),
           "Kept - real business losses, analysed in insights"))

# 6. missing region -> fill from state (each US state belongs to one region)
state_region = df.dropna(subset=["region"]).groupby("state")["region"].agg(lambda s: s.mode()[0])
nr = df["region"].isna().sum()
df["region"] = df["region"].fillna(df["state"].map(state_region))
dq.append(("Missing region", int(nr), "Filled from state -> region mapping"))

# 7. missing customer_id -> recover from customer_name
nc = df["customer_id"].isna().sum()
name_to_id = df.dropna(subset=["customer_id"]).drop_duplicates("customer_name").set_index("customer_name")["customer_id"]
df["customer_id"] = df["customer_id"].fillna(df["customer_name"].map(name_to_id)).fillna("UNKNOWN")
dq.append(("Missing customer_id", int(nc), f"Recovered from name; {int((df['customer_id']=='UNKNOWN').sum())} left as UNKNOWN"))

# 8. ship date before order date
bad_ship = (df["ship_date"] < df["order_date"]).sum()
dq.append(("ship_date before order_date", int(bad_ship), "Flagged; ship_days set to NULL"))

# 9. same Product ID used for different product names (known Kaggle issue)
multi = df.groupby("product_id")["product_name"].nunique()
dq.append(("Product ID shared by 2 different product names", int((multi > 1).sum()),
           "Surrogate product_key created (product_id + name)"))

df = df.sort_values(["order_date", "order_id", "row_id"]).reset_index(drop=True)
df.to_csv(OUT + "clean_sales.csv", index=False, date_format="%Y-%m-%d")
pd.concat(rejected).to_csv(OUT + "rejected_rows.csv", index=False)

# ---------- star schema ----------
dim_customer = df.drop_duplicates("customer_id")[["customer_id", "customer_name", "segment"]].sort_values("customer_id")
dim_product = (df.drop_duplicates(["product_id", "product_name"])
               [["product_id", "product_name", "category", "sub_category"]].sort_values(["product_id", "product_name"]))
dim_product.insert(0, "product_key", range(1, len(dim_product) + 1))
dim_location = (df.drop_duplicates(["country", "state", "city", "postal_code"])
                [["country", "state", "city", "postal_code", "region"]].sort_values(["region", "state", "city"]))
dim_location.insert(0, "location_key", range(1, len(dim_location) + 1))
dates = pd.date_range(df["order_date"].min(), df["order_date"].max())
dim_date = pd.DataFrame({"date_key": dates.strftime("%Y%m%d").astype(int), "full_date": dates.strftime("%Y-%m-%d"),
                         "year": dates.year, "quarter": dates.quarter, "month_no": dates.month,
                         "month_name": dates.strftime("%b"), "weekday": dates.strftime("%a")})
fact = (df.merge(dim_product[["product_key", "product_id", "product_name"]], on=["product_id", "product_name"])
          .merge(dim_location[["location_key", "country", "state", "city", "postal_code"]],
                 on=["country", "state", "city", "postal_code"]))
fact["date_key"] = fact["order_date"].dt.strftime("%Y%m%d").astype(int)
fact["ship_days"] = (fact["ship_date"] - fact["order_date"]).dt.days
fact.loc[fact["ship_days"] < 0, "ship_days"] = pd.NA
fact["ship_days"] = fact["ship_days"].astype("Int64")
fact["ship_date"] = fact["ship_date"].dt.strftime("%Y-%m-%d")
fact = fact.sort_values("row_id" if not TEST else "date_key")[
    ["row_id", "order_id", "date_key", "ship_date", "ship_mode", "customer_id", "product_key",
     "location_key", "sales", "quantity", "discount", "profit", "ship_days"]]
assert len(fact) == len(df), "join lost rows"
for name, t in [("dim_customer", dim_customer), ("dim_product", dim_product), ("dim_location", dim_location),
                ("dim_date", dim_date), ("fact_sales", fact)]:
    t.to_csv(f"{OUT}{name}.csv", index=False)

# ---------- report ----------
title = "Cleaning test on injected-error file" if TEST else "Data-Quality Report"
lines = [f"# {title}\n", f"- Source file: `{RAW}`", f"- Raw rows: **{start_rows:,}**",
         f"- Clean rows: **{len(df):,}**",
         f"- Rejected rows: **{sum(len(r) for r in rejected):,}** (see `{OUT}rejected_rows.csv`)\n",
         "| # | Check | Rows affected | Action |", "|---|---|---|---|"]
lines += [f"| {i} | {c} | {n:,} | {a} |" for i, (c, n, a) in enumerate(dq, 1)]
lines += ["\n## Control totals (used for reconciliation)\n",
          f"- Total sales: **{df['sales'].sum():,.2f}**", f"- Total profit: **{df['profit'].sum():,.2f}**",
          f"- Distinct orders: **{df['order_id'].nunique():,}**", f"- Order lines: **{len(df):,}**",
          f"- Star schema: {len(dim_customer)} customers, {len(dim_product)} products, "
          f"{len(dim_location)} locations, {len(dim_date)} dates, {len(fact):,} fact rows"]
open(REPORT, "w").write("\n".join(lines) + "\n")
print("\n".join(lines))
