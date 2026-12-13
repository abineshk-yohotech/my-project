# Day 3 (second half) - Task 2 : merging datasets
# name : <Abinesh k>

from io import StringIO

import pandas as pd

# ---- cleaned orders (same cleaning as the previous task, kept short) ----
raw_orders = """order_id,customer_id,amount
1,101,500
2,102,
3,101,700
3,101,700
4,103,300
5,104,900
"""
order_df = pd.read_csv(StringIO(raw_orders)).drop_duplicates()
order_df["amount"] = order_df["amount"].fillna(order_df["amount"].median()).astype(int)
order_df["order_id"] = order_df["order_id"].astype(str)

# ---- customers.csv ----
with open("customers.csv", "w") as fh:
    fh.write("customer_id,name,city\n")
    fh.write("101,Arun,Chennai\n")
    fh.write("102,Priya,Mumbai\n")
    fh.write("103,Rahul,Chennai\n")
    fh.write("105,Divya,Bangalore\n")
cust_df = pd.read_csv("customers.csv")

# ---- 1. inner join: only customers that appear on BOTH sides ----
matched = pd.merge(order_df, cust_df, on="customer_id", how="inner")
lost_ids = sorted(set(order_df["customer_id"]) - set(matched["customer_id"]))
lost_text = ", ".join(str(i) for i in lost_ids)
print(matched)
print(f"Inner join rows: {len(matched)} (customer {lost_text} dropped)")

# ---- 2. left join starting from customers: keeps every customer ----
every_customer = pd.merge(cust_df, order_df, on="customer_id", how="left")
# a customer with no orders gets an empty (NaN) order_id
no_order_names = every_customer.loc[every_customer["order_id"].isna(), "name"]
print("No orders:", ", ".join(no_order_names))

# ---- 3. outer join: keeps everything from both sides ----
# indicator=True adds a _merge column that says where each row came from
full = pd.merge(order_df, cust_df, on="customer_id", how="outer", indicator=True)
orphans = full.loc[full["_merge"] == "left_only", "customer_id"]   # order side only
for cid in orphans:
    print("Order without customer: customer_id", cid)

# ---- when to use each join (3 lines) ----
print("\nWhen to use which join:")
print("inner -> when I only care about records that exist in both tables (orders with a known customer)")
print("left  -> when I must keep every row of the main table, even with no match (all customers, with or without orders)")
print("outer -> when I want everything from both tables and need to spot mismatches on either side")

# ---- Bonus: combine two monthly files with concat, then groupby again ----
with open("jan_orders.csv", "w") as fh:
    fh.write("order_id,customer_id,amount\n1,101,500\n2,102,600\n3,103,300\n")
with open("feb_orders.csv", "w") as fh:
    fh.write("order_id,customer_id,amount\n4,101,700\n5,104,900\n6,102,250\n")

jan = pd.read_csv("jan_orders.csv")
feb = pd.read_csv("feb_orders.csv")

# ignore_index=True gives the stacked table a fresh 0,1,2... row number
both_months = pd.concat([jan, feb], ignore_index=True)
print("\nJan + Feb together:")
print(both_months)

print("\nTotal per customer for both months:")
print(both_months.groupby("customer_id").agg(
    total=("amount", "sum"),
    orders=("order_id", "count"),
))