# Week 1 - Day 1 | Task 1: Sales Report Basics
# Written by: <Abinesh k>

# ---------------- Part 1: one variable for every data type ----------------
branch_name = "Chennai Branch"                  # str
total_days = 6                                  # int
avg_sale = 9216.67                              # float
sales = [12000, 0, 8500, 15000, -200, 9800]     # list
shop_info = {"manager": "Priya", "city": "Chennai"}   # dict
sale_months = {"Jan", "Feb", "Mar"}             # set
financial_year = ("FY", 2026)                   # tuple

print("--- Data types ---")
for value in (branch_name, total_days, avg_sale, sales,
              shop_info, sale_months, financial_year):
    print(value, type(value))

# ---------------- Part 2: for loop version ----------------
print("\n--- Sales report (for loop) ---")
target = 30000
running_total = 0
crossed_target = False

for amount in sales:
    # zero or negative sales are not real sales, so move on
    if amount <= 0:
        print(f"Skipped invalid value {amount}")
        continue

    running_total += amount
    print(f"Added {amount} total {running_total}")

    # no need to look at the remaining sales once we pass the target
    if running_total > target:
        crossed_target = True
        break

if crossed_target:
    print(f"Target reached. Stopped at {running_total}")
elif running_total == target:
    print(f"Target met exactly at {running_total}")
else:
    print(f"Target not reached. Total is {running_total}")

# ---------------- Bonus: same logic using a while loop ----------------
print("\n--- Sales report (while loop) ---")
running_total = 0
crossed_target = False
pos = 0

while pos < len(sales):
    amount = sales[pos]
    pos += 1          # moved up here so that 'continue' can't cause an infinite loop

    if amount <= 0:
        print(f"Skipped invalid value {amount}")
        continue

    running_total += amount
    print(f"Added {amount} total {running_total}")

    if running_total > target:
        crossed_target = True
        break

if crossed_target:
    print(f"Target reached. Stopped at {running_total}")
elif running_total == target:
    print(f"Target met exactly at {running_total}")
else:
    print(f"Target not reached. Total is {running_total}")

