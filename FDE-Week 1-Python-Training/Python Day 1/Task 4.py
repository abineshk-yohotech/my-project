# Week 1 - Day 1 (Second Half) | Task 2: Inheritance and Overriding
# Written by: <Abinesh k>


class InsufficientFundsError(Exception):
    """Raised when a withdrawal is not allowed."""
    pass


# Parent class (same as Task 1, copied here so this file runs on its own)
class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"{self.owner} deposited {amount} -> balance {self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientFundsError(
                f"Insufficient funds: balance {self.balance}, requested {amount}"
            )
        self.balance -= amount
        print(f"{self.owner} withdrew {amount} -> balance {self.balance}")

    def show(self):
        print(f"Account holder: {self.owner} | Balance: {self.balance}")

    def __str__(self):
        return f"{self.owner}'s account, balance = {self.balance}"


# Child class
class SavingsAccount(Account):
    def __init__(self, owner, balance=0, min_balance=500):
        super().__init__(owner, balance)    # parent sets owner and balance
        self.min_balance = min_balance      # only the savings account has this

    # overriding: same method name, but the rule is stricter
    def withdraw(self, amount):
        money_left = self.balance - amount
        if money_left < self.min_balance:
            raise InsufficientFundsError(
                f"Insufficient funds: balance {self.balance}, requested {amount}"
            )
        self.balance = money_left
        print(f"{self.owner} withdrew {amount} -> balance {self.balance}")


# ---- test ----
priya = SavingsAccount("Priya", 1500)

for request in [1200, 800]:
    try:
        priya.withdraw(request)
    except InsufficientFundsError as err:
        print("Error:", err)

print(isinstance(priya, Account))
# True, because SavingsAccount inherits from Account, so a savings account IS an account.

print(priya)   # bonus: __str__ is inherited from Account