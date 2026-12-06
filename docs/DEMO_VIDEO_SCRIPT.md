# Demo Video Script (3 minutes)

**Recording tool:** Windows **Win + Alt + R** (Xbox Game Bar) or OBS Studio. Record at 1080p with the microphone on.
**Upload:** YouTube as *Unlisted* (or Google Drive "Anyone with link"), then paste the link in the README and on the portal.

| Time | Show on screen | What to say |
|---|---|---|
| 0:00–0:20 | README on GitHub (title + problem statement) | "This is my Sales Performance Dashboard project. Using the Kaggle Superstore data, I built a pipeline from Python cleaning to an Oracle star schema to Power BI, to find out what drives sales and profit." |
| 0:20–0:45 | `data/Sample - Superstore.csv` in Excel, then `reports/data_quality_report.md` | "The raw file has 9,994 rows. My cleaning script checks duplicates, nulls, negative amounts and date formats. It found 1 duplicate and 32 shared product IDs." |
| 0:45–1:05 | cmd: run `run_all.bat`, then `reports/test_cleaning_report.md` | "To test every case, I injected errors into a copy: nulls, negatives, wrong dates and duplicates. The script caught all of them." |
| 1:05–1:35 | SQL Developer: the 5 tables, then run Q2 (top 10 with RANK) and Q3 (LAG growth) | "In Oracle I created a star schema with one fact table and four dimensions, with constraints that block negative sales. Here are the top 10 products using RANK and month-on-month growth using LAG." |
| 1:35–1:50 | SQL Developer: `05_reconciliation.sql` result | "Total sales match the source within 0.012%, which is inside the 0.1% target." |
| 1:50–2:35 | Power BI: KPI cards → Year slicer → Region slicer → drill down Category → Sub-category | "The dashboard has 6 KPIs and 4 slicers. When I filter West, sales are 725 thousand dollars, the same as SQL. Drilling into Furniture shows that Tables lose money." |
| 2:35–3:00 | Final_Report.pdf insights page | "Key insights: sales grew 51%, Q4 brings 38% of sales, and discounts above 20% turn orders into losses. My recommendation is to cap discounts at 20%. Thank you." |
