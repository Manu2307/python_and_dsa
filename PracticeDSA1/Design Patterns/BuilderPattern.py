"""
The Builder Pattern let's you create complex design step by step
"""


class PizzaBuilder:
    def __init__(self):
        self.toppings=None
        self.cheese=None

    def show(self):
        return f"Pizza with {self.toppings} and {self.cheese}"




class Pizza:
    def __init__(self):
        self.pizza = PizzaBuilder()
    def add_toppings(self, toppings):
        self.pizza.toppings = toppings
        return self
    def add_cheese(self, cheese):
        self.pizza.cheese = cheese
        return self
    def build(self):
        return self.pizza

p = Pizza()
my_pizza = p.add_toppings("chilli toppings").add_cheese("double cheese").build()
print(my_pizza.show())