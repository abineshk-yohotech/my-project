# Week 1 - Day 1 (Second Half) | Task 1: Bank Account Class
# Written by: <Abinesh k>


class InsufficientFundsError(Exception):
    """Raised when someone tries to take out more money than allowed."""
    pass


class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount
        print(f"{self.owner} deposited {amount} -> balance {self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientFundsError(
                f"Insufficient funds: balance {self.balance}, requested {amount}"
            )
        self.balance = self.balance - amount
        print(f"{self.owner} withdrew {amount} -> balance {self.balance}")

    def show(self):
        print(f"Account holder: {self.owner} | Balance: {self.balance}")

    # Bonus: lets print(account) show something readable
    def __str__(self):
        return f"{self.owner}'s account, balance = {self.balance}"


# ---- test ----
arun = Account("Arun", 1000)

try:
    arun.deposit(500)
    arun.withdraw(2000)       # more than 1500, so this will raise the error
except InsufficientFundsError as err:
    print("Error:", err)
finally:
    print("Transaction finished")   # prints no matter what

# bonus check
print(arun)