# Encapsulation with private attributes

# Explanation:
# A single underscore is a convention. A double underscore triggers name mangling.

class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def get_balance(self):
        return self.__balance


account = BankAccount(1000)
account.deposit(500)
print("Balance:", account.get_balance())

# python3 Basics/oops/10_encapsulation_private.py
