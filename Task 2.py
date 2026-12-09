# Week 1 - Day 1 | Task 2: Functions and Comprehensions
# Written by: <Abinesh k>

prices = [500, 1200, 800, 2500, 300]


def apply_discount(price, discount=10):
    """Returns the price after cutting 'discount' percent (default 10)."""
    amount_off = price * discount / 100
    return price - amount_off


def total(*args):
    """Adds up however many numbers are passed in."""
    result = 0
    for n in args:
        result += n
    return result


def describe(**kwargs):
    """Prints every key and value that was passed in."""
    for key, value in kwargs.items():
        print(f"   {key} = {value}")


# ---- testing the functions ----
print("apply_discount(1000) ->", apply_discount(1000))
print("apply_discount(1000, 25) ->", apply_discount(1000, 25))
print("total(5, 10, 15) ->", total(5, 10, 15))

print("describe(name='Pen', price=20, stock=100) ->")
describe(name="Pen", price=20, stock=100)

# ---- list comprehension: only prices above 1000 ----
expensive = [p for p in prices if p > 1000]
print("Above 1000:", expensive)

# ---- map + lambda: add 18% GST and round to 2 decimals ----
gst_prices = list(map(lambda p: round(p * 1.18, 2), prices))
print("With GST:", gst_prices)

# ---- filter: keep only prices below 1000 ----
cheap = list(filter(lambda p: p < 1000, prices))
print("Below 1000:", cheap)