# Data-Quality Report

- Source file: `data/Sample - Superstore.csv`
- Raw rows: **9,994**
- Clean rows: **9,993**
- Rejected rows: **1** (see `data/rejected_rows.csv`)

| # | Check | Rows affected | Action |
|---|---|---|---|
| 1 | Region text with extra spaces / wrong case | 0 | Trimmed + Title Case |
| 2 | Duplicate rows (all columns except Row ID) | 1 | Removed, first copy kept |
| 3 | order_date not in source format M/D/YYYY | 0 | Parsed YYYY-MM-DD / DD-MM-YYYY |
| 4 | Unparseable / missing order_date | 0 | Rejected |
| 5 | Missing / non-numeric sales, quantity, discount or profit | 0 | Rejected |
| 6 | Negative or zero sales / quantity | 0 | Rejected |
| 7 | Discount outside 0-80% | 0 | Checked (0 expected) |
| 8 | Negative profit (loss-making lines) | 1,870 | Kept - real business losses, analysed in insights |
| 9 | Missing region | 0 | Filled from state -> region mapping |
| 10 | Missing customer_id | 0 | Recovered from name; 0 left as UNKNOWN |
| 11 | ship_date before order_date | 0 | Flagged; ship_days set to NULL |
| 12 | Product ID shared by 2 different product names | 32 | Surrogate product_key created (product_id + name) |

## Control totals (used for reconciliation)

- Total sales: **2,296,919.49**
- Total profit: **286,409.08**
- Distinct orders: **5,009**
- Order lines: **9,993**
- Star schema: 793 customers, 1894 products, 632 locations, 1458 dates, 9,993 fact rows
