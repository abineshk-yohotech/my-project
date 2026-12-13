# Day 3 (second half) - Task 1 : cleaning and aggregating the orders data
# name : <Abinesh k>

import pandas as pd

raw_orders = """order_id,customer_id,amount
1,101,500
2,102,
3,101,700
3,101,700
4,103,300
5,104,900
"""
with open("orders.csv", "w") as fh:
    fh.write(raw_orders)

order_df = pd.read_csv("orders.csv")

# ---- step 1: what is wrong with the data? ----
empty_cells = order_df.isna().sum()
repeated_rows = order_df.duplicated().sum()
print(f"Missing: amount {empty_cells['amount']} | Duplicates: {repeated_rows}")

# ---- step 2: remove the duplicate FIRST, then calculate the median ----
# the order matters! with the duplicate still inside, the median would be 700
# and not 600, because 700 would be counted twice.
order_df = order_df.drop_duplicates()

middle_value = order_df["amount"].median()
print("Median used:", middle_value)

# dropna() would have deleted order 2 completely, but I want to keep that
# order, so I fill the gap with the median instead
order_df["amount"] = order_df["amount"].fillna(middle_value)

# ---- step 3: make sure the data types are right ----
order_df["amount"] = pd.to_numeric(order_df["amount"]).astype(int)   # numbers
order_df["order_id"] = order_df["order_id"].astype(str)              # text
print("\nData types now:")
print(order_df.dtypes)

# ---- step 4: total and number of orders for every customer ----
per_customer = order_df.groupby("customer_id").agg(
    total=("amount", "sum"),
    orders=("order_id", "count"),
)
print()
print(per_customer)