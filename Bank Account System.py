# 1. Bank Account System
# Create a BankAccount class with methods for deposit, withdraw, and check_balance.
# Extend it into subclasses like SavingsAccount and CurrentAccount with different rules (e.g., withdrawal limits, minimum balance).
class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Rs.{amount} has been deposted in bank account")

    def withdraw(self, amount):
        if amount > self.balance:
            print("❌ Insufficient funds")
        else:
            self.balance -= amount
            print(f"Amount has been withdrawn Rs.{amount}")

    def check_balance(self):
        print(f"Available balance: Rs.{self.balance}")
        return self.balance

# ------ Saving Account -------
class SavingAccount(BankAccount):
    def __init__(self, balance=0, withdrawal_limit = 25000, minimum_bal = 5000):
        super().__init__(balance)
        self.withdrawal_limit = withdrawal_limit
        self.minimum_bal = minimum_bal

    def withdraw(self, amount):
        if amount > self.withdrawal_limit:
            print(f"❌ withdrawl exceeds the limit of {self.withdrawal_limit}")
        elif self.balance - amount < self.minimum_bal:
            print(f"❌ Cannot withdrawl the minimum balance is Rs.{self.minimum_bal}")
        else:
            super().withdraw(amount)

class CurrentAccount(BankAccount):
    def __init__(self, balance=0, overdraft_lmt = 10000):
        super().__init__(balance)
        self.overdraft_lmt = overdraft_lmt
    
    def withdraw(self, amount):
        if amount > self.balance + self.overdraft_lmt:
            print(f"❌ Amount exceeds the limits, maximum overdraft is Rs.{self.overdraft_lmt}")
        else:
            self.balance -= amount
            if (self.balance < 0):
                print(f" Using overdraft. current balance is Rs.{self.balance}")
            else:
                print(f"Rs.{amount} has been withdrawn")

print("---- Savings Account ----")
s1 = SavingAccount(balance=20000)
s1.deposit(5000)
s1.withdraw(26000)   # exceeds withdrawal limit
s1.withdraw(17000)   # goes below minimum balance
s1.withdraw(10000)   # valid withdrawal
s1.check_balance()

print("\n---- Current Account ----")
c1 = CurrentAccount(balance=5000, overdraft_lmt=10000)
c1.deposit(3000)
c1.withdraw(12000)   # uses overdraft
c1.withdraw(7000)    # exceeds overdraft
c1.check_balance()