"""
Factory Pattern

Instead of creating objects directly, we can accept the names and then create the object for that class based on the name
"""

class Apple:
    def print(self):
        print("you called Apple class")


class Ball:
    def print(self):
        print("you called Ball class")



def call_by_name(name):
    if name == 'apple':
        Apple().print()
    elif name == 'Ball':
        Ball().print()



call_by_name('Ball')