
    # ---------- Task 2: SavingsAccount ----------
class SavingsAccount(Account):
    def __init__(self, owner, balance=0, min_balance=500):
        super().__init__(owner, balance)      # reuse parent constructor
        self.min_balance = min_balance

    def withdraw(self, amount):               # overrides Account.withdraw
        if self.balance - amount < self.min_balance:
            raise InsufficientFundsError(
                f"Insufficient funds: balance {self.balance}, requested {amount}"
            )
        self.balance -= amount
        print(f"{self.owner} withdrew {amount} -> balance {self.balance}")


# ---------- Task 2 test ----------
priya = SavingsAccount("Priya", 1500)

for amount in (1200, 800):
    try:
        priya.withdraw(amount)
    except InsufficientFundsError as e:
        print("Error:", e)

print(isinstance(priya, Account))
# A SavingsAccount IS an Account: isinstance returns True for the class and its parents.

# ---------- Bonus: __str__ ----------
print()
print(priya)    # SavingsAccount inherits __str__ from Account