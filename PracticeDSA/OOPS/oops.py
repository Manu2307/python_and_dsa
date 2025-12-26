# ------- Encapsulation -------------------

class BankAccount:
    def __init__(self, account, balance=0):
        self.__account = account
        self.__balance = balance

    def get_balance(self):
        # print(self.__balance)
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
        else:
            raise Exception("Invalid deposit amount")

    def withdraw(self, amount):
        if amount and amount < self.__balance:
            self.__balance -= amount
        else:
            print("Insufficient balance")


acc = BankAccount("testaccount123")
acc.deposit(1000)
acc.withdraw(500)
acc.withdraw(50)
acc.get_balance()
print("HIIIIIIIII", acc._BankAccount__balance)


class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary

    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, amount):
        if amount < 0:
            raise ValueError("Salary cannot be negative")
        self.__salary = amount


emp = Employee("usha", 100000)
print(emp.salary)
emp.salary = 120000
print(emp.salary)

#---------------------------------------------------------------------------------------------
#Abstraction

from abc import ABC, abstractmethod

class Database(ABC):
    @abstractmethod
    def connect(self):
        pass

    @abstractmethod
    def execute_query(self, query: str):
        pass


class PostgresDB(Database):
    def connect(self):
        print("Connected to PostgreSQL.")
    def execute_query(self, query):
        print(f"Executing '{query}' on PostgreSQL.")


class MongoDB(Database):
    def connect(self):
        print("Connected to MongoDB.")
    def execute_query(self, query):
        print(f"Executing '{query}' on MongoDB.")


# Usage
def run_query(db: Database, query: str):
    db.connect()
    db.execute_query(query)

run_query(PostgresDB(), "SELECT * FROM users;")
run_query(MongoDB(), "{ find: 'users' }")


from abc import ABC, abstractmethod

# Abstraction: Define common interface
class PaymentGateway(ABC):
    @abstractmethod
    def pay(self, amount: float):
        pass


# Implementation 1: PayPal
class PayPalGateway(PaymentGateway):
    def pay(self, amount):
        print(f"Processing ${amount} through PayPal...")


# Implementation 2: Stripe
class StripeGateway(PaymentGateway):
    def pay(self, amount):
        print(f"Processing ${amount} through Stripe...")


# Usage
def process_payment(gateway: PaymentGateway, amount: float):
    gateway.pay(amount)

paypal = PayPalGateway()
stripe = StripeGateway()

process_payment(paypal, 100)
process_payment(stripe, 200)


#-------------------------------------------------------------------------------------
#Polymorphism

class PaymentProcessor:
    def pay(self, amount: float):
        raise NotImplementedError("Subclasses must implement this method")


class CreditCardProcessor(PaymentProcessor):
    def pay(self, amount: float):
        print(f"Processing ₹{amount} via Credit Card...")


class UPIProcessor(PaymentProcessor):
    def pay(self, amount: float):
        print(f"Processing ₹{amount} via UPI...")


class PayPalProcessor(PaymentProcessor):
    def pay(self, amount: float):
        print(f"Processing ₹{amount} via PayPal...")


# Function demonstrating polymorphism
def complete_payment(processor: PaymentProcessor, amount: float):
    processor.pay(amount)


# Different processors, same interface
complete_payment(CreditCardProcessor(), 500)
complete_payment(UPIProcessor(), 700)
complete_payment(PayPalProcessor(), 1200)


#---------------------------------------------------------------------------------
# Singleton Pattern
class LoggerSingleton:
    _instance = None  # class-level variable

    def __new__(cls):
        if cls._instance is None:
            print("Creating new database connection...")
            cls._instance = "" #CustomLogger(loggername, loglevel)
        return cls._instance


# Client code
db1 = LoggerSingleton()
db2 = LoggerSingleton()

print(db1 is db2)  # ✅ True
# db1.connect()


# Startegy pattern
# Strategy interface
class PaymentStrategy:
    async def pay(self, amount):
        raise NotImplementedError

# Concrete strategies
class CreditCardPayment(PaymentStrategy):
    async def pay(self, amount):
        print(f"Paid ${amount} using Credit Card")

class PayPalPayment(PaymentStrategy):
    async def pay(self, amount):
        print(f"Paid ${amount} using PayPal")

class CryptoPayment(PaymentStrategy):
    async def pay(self, amount):
        print(f"Paid ${amount} using Crypto")

# Context class
class PaymentContext:
    def __init__(self, strategy: PaymentStrategy):
        self.strategy = strategy

    async def execute_payment(self, amount):
        await self.strategy.pay(amount)

# Usage (dynamic selection)
import asyncio

async def main():
    method = "paypal"  # This could come from the UI

    strategy_map = {
        "credit": CreditCardPayment(),
        "paypal": PayPalPayment(),
        "crypto": CryptoPayment(),
    }

    context = PaymentContext(strategy_map[method])
    await context.execute_payment(150)

asyncio.run(main())


import time
from functools import wraps

def retry(max_retries=3, delay=2, exceptions=(Exception,)):
    """
    Simple retry decorator.
    Retries the function if it raises one of the specified exceptions.
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_retries):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    print(f"Error: {e}. Retry {attempt + 1} of {max_retries}...")
                    time.sleep(delay)
            # If all retries fail, re-raise the last exception
            raise
        return wrapper
    return decorator

def bubble_sort_dict(data):
    items = list(data.items())  # convert dict to list of (key, value) pairs
    n = len(items)

    for i in range(n):
        for j in range(0, n - i - 1):
            # Compare based on value (second element of tuple)
            if items[j][1] < items[j + 1][1]:
                items[j], items[j + 1] = items[j + 1], items[j]

    return dict(items)

data = {'a': 5, 'b': 1, 'c': 3, 'd': 2}
sorted_data = bubble_sort_dict(data)
print(sorted_data)
