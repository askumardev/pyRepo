# SOLID: Single Responsibility Principle

# Explanation:
# A class should have one reason to change.

class Invoice:
    def __init__(self, amount):
        self.amount = amount


class InvoicePrinter:
    def print_invoice(self, invoice):
        print(f"Invoice amount: {invoice.amount}")


invoice = Invoice(2500)
InvoicePrinter().print_invoice(invoice)

# python3 Basics/oops/24_solid_single_responsibility.py
