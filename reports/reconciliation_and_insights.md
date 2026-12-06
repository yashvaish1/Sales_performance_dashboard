# Reconciliation & Insights

## 1. Reconciliation: Kaggle source vs clean (Python) vs SQL

| Metric | Kaggle source CSV | Clean data (Python) | SQL star schema | Source vs SQL diff % | Pass (<0.1%) |
|---|---|---|---|---|---|
| Order lines | 9,994.00 | 9,993.00 | 9,993.00 | 0.0100 | PASS |
| Orders | 5,009.00 | 5,009.00 | 5,009.00 | 0.0000 | PASS |
| Total sales | 2,297,200.86 | 2,296,919.49 | 2,296,919.49 | 0.0122 | PASS |
| Total profit | 286,397.02 | 286,409.08 | 286,409.08 | 0.0042 | PASS |
| Units | 37,873.00 | 37,871.00 | 37,871.00 | 0.0053 | PASS |

The tiny source-vs-clean difference is the 1 duplicate row removed during cleaning (documented in the data-quality report).

| Check | Result |
|---|---|
| Top 10 products: Python order = SQL RANK() order | PASS |
| Monthly trend: all 48 months equal (Python vs SQL) | PASS |

**Overall: ALL CHECKS PASSED**

## 2. Headline KPIs

- Total sales: $2,296,919 | Profit: $286,409 | Margin: 12.5%
- Orders: 5,009 | Avg order value: $458.56 | Units: 37,871 | Customers: 793

## 3. Sales by year

|   year |      sales |    profit |   orders |
|-------:|-----------:|----------:|---------:|
|   2014 | 483,966.13 | 49,556.03 |      969 |
|   2015 | 470,532.51 | 61,618.60 |     1038 |
|   2016 | 609,205.60 | 81,795.17 |     1315 |
|   2017 | 733,215.26 | 93,439.27 |     1687 |

## 4. Top 10 products by sales

| product_name                                                                | category        |     sales |    profit |   rnk |
|:----------------------------------------------------------------------------|:----------------|----------:|----------:|------:|
| Canon imageCLASS 2200 Advanced Copier                                       | Technology      | 61,599.82 | 25,199.93 |     1 |
| Fellowes PB500 Electric Punch Plastic Comb Binding Machine with Manual Bind | Office Supplies | 27,453.38 |  7,753.04 |     2 |
| Cisco TelePresence System EX90 Videoconferencing Unit                       | Technology      | 22,638.48 | -1,811.08 |     3 |
| HON 5400 Series Task Chairs for Big and Tall                                | Furniture       | 21,870.58 |      0.00 |     4 |
| GBC DocuBind TL300 Electric Binding System                                  | Office Supplies | 19,823.48 |  2,233.51 |     5 |
| GBC Ibimaster 500 Manual ProClick Binding System                            | Office Supplies | 19,024.50 |    760.98 |     6 |
| Hewlett Packard LaserJet 3310 Copier                                        | Technology      | 18,839.69 |  6,983.88 |     7 |
| HP Designjet T520 Inkjet Large Format Printer - 24" Color                   | Technology      | 18,374.90 |  4,094.98 |     8 |
| GBC DocuBind P400 Electric Binding System                                   | Office Supplies | 17,965.07 | -1,878.17 |     9 |
| High Speed Automatic Electric Letter Opener                                 | Office Supplies | 17,030.31 |   -262.00 |    10 |

## 5. Region performance

| region   |      sales |     profit |   margin_pct |   share_pct |
|:---------|-----------:|-----------:|-------------:|------------:|
| West     | 725,457.82 | 108,418.45 |        14.90 |       31.60 |
| East     | 678,499.87 |  91,534.84 |        13.50 |       29.50 |
| Central  | 501,239.89 |  39,706.36 |         7.90 |       21.80 |
| South    | 391,721.91 |  46,749.43 |        11.90 |       17.10 |

## 6. Category year-over-year

| category        |   year |      sales |   yoy_pct |   margin_pct |
|:----------------|-------:|-----------:|----------:|-------------:|
| Furniture       |   2014 | 156,911.48 |    nan    |         3.50 |
| Furniture       |   2015 | 170,518.24 |      8.70 |         1.80 |
| Furniture       |   2016 | 198,901.44 |     16.60 |         3.50 |
| Furniture       |   2017 | 215,387.27 |      8.30 |         1.40 |
| Office Supplies |   2014 | 151,776.41 |    nan    |        14.90 |
| Office Supplies |   2015 | 137,233.46 |     -9.60 |        18.30 |
| Office Supplies |   2016 | 183,939.98 |     34.00 |        19.10 |
| Office Supplies |   2017 | 246,097.17 |     33.80 |        16.10 |
| Technology      |   2014 | 175,278.23 |    nan    |        12.30 |
| Technology      |   2015 | 162,780.81 |     -7.10 |        20.60 |
| Technology      |   2016 | 226,364.18 |     39.10 |        17.60 |
| Technology      |   2017 | 271,730.81 |     20.00 |        18.70 |

## 7. Discount band vs margin

| band   |   lines |        sales |     profit |   margin_pct |
|:-------|--------:|-------------:|-----------:|-------------:|
| 0%     |    4798 | 1,087,908.47 | 320,987.60 |        29.50 |
| 1-20%  |    3803 |   846,522.24 | 100,785.47 |        11.90 |
| 21-40% |     459 |   233,856.53 | -35,805.41 |       -15.30 |
| >40%   |     933 |   128,632.25 | -99,558.59 |       -77.40 |

## 8. Loss-making sub-categories

| sub_category   |      sales |     profit |
|:---------------|-----------:|-----------:|
| Tables         | 206,965.53 | -17,725.48 |
| Bookcases      | 114,880.00 |  -3,472.56 |
| Supplies       |  46,673.54 |  -1,189.10 |

## 9. Seasonality

- Q4 (Oct-Dec) = **38.2%** of all sales.
