# SOLID principles overview

# Explanation:
# SOLID describes maintainable object-oriented design:
# S: Single Responsibility
# O: Open/Closed
# L: Liskov Substitution
# I: Interface Segmentation
# D: Dependency Inversion

from abc import ABC, abstractmethod


class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass


class CardPayment(Payment):
    def pay(self, amount):
        print("Paid", amount, "by card")


class CashPayment(Payment):
    def pay(self, amount):
        print("Paid", amount, "by cash")


class Checkout:
    def __init__(self, payment):
        self.payment = payment

    def process(self, amount):
        self.payment.pay(amount)


Checkout(CardPayment()).process(100)

# python3 Basics/oops/25_solid_principles.py
