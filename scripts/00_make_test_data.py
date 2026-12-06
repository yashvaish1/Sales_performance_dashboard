"""Step 0 (testing): make a copy of the Kaggle file with known errors injected,
so we can PROVE the cleaning script catches every test case in the brief:
null/duplicate rows, negative amounts, date format errors, region text issues.
Run:  python scripts/00_make_test_data.py   then   python scripts/01_clean_transform.py --test
"""
import os
import numpy as np
import pandas as pd
from common import SOURCE, ENCODING

rng = np.random.default_rng(42)
df = pd.read_csv(SOURCE, encoding=ENCODING, dtype=str)
n = len(df)
pick = lambda k: rng.choice(n, k, replace=False)
expected = {}

i = pick(50); df.loc[i, "Region"] = None;                            expected["Missing region"] = 50
i = pick(20); df.loc[i, "Customer ID"] = None;                       expected["Missing customer_id"] = 20
i = pick(30); df.loc[i, "Sales"] = "-" + df.loc[i, "Sales"];         expected["Negative sales"] = 30
i = pick(200); df.loc[i, "Order Date"] = pd.to_datetime(df.loc[i, "Order Date"], format="%m/%d/%Y").dt.strftime("%Y-%m-%d")
expected["Date in YYYY-MM-DD format"] = 200
i = pick(5); df.loc[i, "Order Date"] = "N/A";                        expected["Unparseable date"] = 5
i = pick(80); df.loc[i, "Region"] = df.loc[i, "Region"].str.lower().radd(" ")
expected["Region lowercase/space"] = 80
dups = df.sample(100, random_state=1); df = pd.concat([df, dups]);   expected["Injected duplicates (+1 already in Kaggle)"] = 100

os.makedirs("data/test", exist_ok=True)
df.to_csv("data/test/raw_with_injected_errors.csv", index=False, encoding=ENCODING)
print("Wrote data/test/raw_with_injected_errors.csv with", len(df), "rows. Injected:")
for k, v in expected.items():
    print(f"  {k}: {v}")
print("(Some picks can overlap, e.g. a null-region row that is also negative, so counts may differ by a few.)")
