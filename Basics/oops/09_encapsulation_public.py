# Public attributes

# Explanation:
# Public attributes and methods are accessible without restrictions.

class BankAccount:
    def __init__(self, balance):
        self.balance = balance


account = BankAccount(1000)
account.balance += 500
print("Balance:", account.balance)

# python3 Basics/oops/09_encapsulation_public.py
