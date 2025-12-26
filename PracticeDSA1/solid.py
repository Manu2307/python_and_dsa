"""Solid

solid-Single Responsibility Principle
class should be responsible for one change
Open, Closed Principle
open for extension, closed for modification

short and sweet example"""

"""
Liskov Substitution Principle means:

You should be able to use a child class wherever a parent class is expected without breaking the program.
class Animal:
    def speak(self):
        print("Animal speaks")

class Dog(Animal):
    def speak(self):
        print("Dog barks")

class Cat(Animal):
    def speak(self):
        print("Cat meows")

# Using child classes in place of parent class
animal1 = Dog()
animal2 = Cat()

animal1.speak()  # Output: Dog barks
animal2.speak()  # Output: Cat meows
✔️ Dog and Cat can replace Animal and the program still works — so this follows LSP.
"""

"""
    ✅ Simple Definition
A class should not be forced to implement methods it does not use.

class Machine:
    def print(self):
        pass

    def scan(self):
        pass

    def fax(self):
        pass

class OldPrinter(Machine):
    def print(self):
        print("Printing...")

    def scan(self):
        raise NotImplementedError("This printer can't scan")

    def fax(self):
        raise NotImplementedError("This printer can't fax")

"""
