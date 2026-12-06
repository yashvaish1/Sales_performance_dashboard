"""Shared paths and helpers."""
SOURCE = "data/Sample - Superstore.csv"      # Kaggle: Superstore Dataset (vivek468), 9,994 rows
ENCODING = "latin-1"                          # the Kaggle file is not UTF-8
COLS = {"Row ID": "row_id", "Order ID": "order_id", "Order Date": "order_date", "Ship Date": "ship_date",
        "Ship Mode": "ship_mode", "Customer ID": "customer_id", "Customer Name": "customer_name",
        "Segment": "segment", "Country": "country", "City": "city", "State": "state",
        "Postal Code": "postal_code", "Region": "region", "Product ID": "product_id",
        "Category": "category", "Sub-Category": "sub_category", "Product Name": "product_name",
        "Sales": "sales", "Quantity": "quantity", "Discount": "discount", "Profit": "profit"}
