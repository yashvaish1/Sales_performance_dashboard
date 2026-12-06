# Cleaning test on injected-error file

- Source file: `data/test/raw_with_injected_errors.csv`
- Raw rows: **10,094**
- Clean rows: **9,958**
- Rejected rows: **136** (see `data/test/rejected_rows.csv`)

| # | Check | Rows affected | Action |
|---|---|---|---|
| 1 | Region text with extra spaces / wrong case | 80 | Trimmed + Title Case |
| 2 | Duplicate rows (all columns except Row ID) | 101 | Removed, first copy kept |
| 3 | order_date not in source format M/D/YYYY | 205 | Parsed YYYY-MM-DD / DD-MM-YYYY |
| 4 | Unparseable / missing order_date | 5 | Rejected |
| 5 | Missing / non-numeric sales, quantity, discount or profit | 0 | Rejected |
| 6 | Negative or zero sales / quantity | 30 | Rejected |
| 7 | Discount outside 0-80% | 0 | Checked (0 expected) |
| 8 | Negative profit (loss-making lines) | 1,866 | Kept - real business losses, analysed in insights |
| 9 | Missing region | 50 | Filled from state -> region mapping |
| 10 | Missing customer_id | 20 | Recovered from name; 0 left as UNKNOWN |
| 11 | ship_date before order_date | 0 | Flagged; ship_days set to NULL |
| 12 | Product ID shared by 2 different product names | 32 | Surrogate product_key created (product_id + name) |

## Control totals (used for reconciliation)

- Total sales: **2,287,487.47**
- Total profit: **284,574.44**
- Distinct orders: **5,001**
- Order lines: **9,958**
- Star schema: 792 customers, 1894 products, 632 locations, 1458 dates, 9,958 fact rows
