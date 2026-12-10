# utils/math_tools.py - small reusable maths helpers


def add(a, b):
    """Return the sum of two numbers."""
    return a + b


def average(numbers):
    """Return the average of a list of numbers (0 if the list is empty)."""
    if len(numbers) == 0:
        return 0
    return sum(numbers) / len(numbers)


# Bonus challenge:
# __name__ is "__main__" only when THIS file is run directly
# (python math_tools.py). When another file imports it, __name__ becomes
# "utils.math_tools", so this block is skipped. That makes it a safe place
# for quick self-tests without them running on every import.
if __name__ == "__main__":
    print("Running math_tools.py directly - quick self test")
    print("add(2, 3) =", add(2, 3))
    print("average([10, 20, 30]) =", average([10, 20, 30]))