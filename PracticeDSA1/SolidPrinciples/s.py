"""
S- Single Responsibility Principle
Each class should have only one reason to change which means it should have only one job or responsibility to do
Here total, we created seperate classes for total and InvoicePrinter, because we don't want to mix two functionalities.
"""



class Invoice:
    def __init__(self, items):
        self.items = items


    def total(self):
        return sum(self.items)




class InvoicePrinter:
    def print_invoice(self, obj):
        print("Total :", obj.total())



invoice = Invoice([100, 200, 100])
InvoicePrinter().print_invoice(invoice)