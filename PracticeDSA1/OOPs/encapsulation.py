class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"{amount} deposited successfully")
        else:
            print(f"Entered {amount} is not valid")
    def withdraw(self, amount):
        if 0< amount < self.__balance:
            self.__balance -= amount
            print(f"{amount} withdrawed successfully")
    def show_balance(self):
        print(self.__balance)
a = Account("Mani", 1000)
a.show_balance()
a.deposit(1000)
a.show_balance()




