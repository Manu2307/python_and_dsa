"""
Interface Segregation Principle

Clients should not be forced to use the methods which they don't need
"""



class Printer:
    def print(self):
        print("printing")



class Scanner:
    def scan(self):
        print("scanning")




class SimplePrinter(Printer):
    pass

class MultiFuntionalMachine(Printer, Scanner):
    pass





m = MultiFuntionalMachine()
m.scan()
m.print()
