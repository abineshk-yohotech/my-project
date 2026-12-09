# ---------- Part 1: Variables of every type ----------
count = 6                          # int
average = 9216.67                  # float
store = "Chennai Branch"           # str
sales = [12000, 0, 8500, 15000, -200, 9800]    # list
manager = {"name": "Priya", "region": "South"} # dict
regions = {"North", "South", "East", "West"}   # set
quarter = ("Q1", 2026)             # tuple

print(count, type(count))
print(average, type(average))
print(store, type(store))
print(sales, type(sales))
print(manager, type(manager))
print(regions, type(regions))
print(quarter, type(quarter))

print()  # blank line for readability

# ---------- Part 2: Loop through sales ----------
TARGET = 30000
total = 0
target_reached = False

for x in sales:
    if x <= 0:
        print(f"Skipped invalid value {x}")
        continue                      # skip zero / negative values

    total += x
    print(f"Added {x} total {total}")

    if total > TARGET:
        target_reached = True
        break                         # stop as soon as total exceeds 30000

# ---------- Part 3: Final result ----------
if target_reached:
    print(f"Target reached. Stopped at {total}")
elif total == TARGET:
    print(f"Target met exactly at {total}")
else:
    print(f"Target not reached. Total is {total}")