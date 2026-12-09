prices = [500, 1200, 800, 2500, 300]

# ---------- Functions ----------
def apply_discount(price, discount=10):
    """Return price after a percentage discount (default 10%)."""
    return price - (price * discount / 100)

def total(*args):
    """Return the sum of any number of values."""
    return sum(args)

def describe(**kwargs):
    """Print every key and value passed in."""
    for key, value in kwargs.items():
        print(f"  {key}: {value}")

# ---------- Step-by-step output ----------
print("apply_discount(1000) ->", apply_discount(1000))
print("apply_discount(1000, 25) ->", apply_discount(1000, 25))
print("total(5, 10, 15) ->", total(5, 10, 15))

print("describe(item='Laptop', price=50000, qty=2) ->")
describe(item="Laptop", price=50000, qty=2)

# List comprehension: prices above 1000
above_1000 = [p for p in prices if p > 1000]
print("Above 1000:", above_1000)

# map() + lambda: add 18% GST, round to 2 decimals
with_gst = list(map(lambda p: round(p * 1.18, 2), prices))
print("With GST:", with_gst)

# filter(): keep prices below 1000
below_1000 = list(filter(lambda p: p < 1000, prices))
print("Below 1000:", below_1000)