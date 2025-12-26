#Method overloading fully won't support in python, but we can mimic it

class Greet:
    def hello(self, name=None):
        if name:
            print(f"Hello, {name}")
        else:
            print(f"Hello")
g = Greet()
g.hello("mani")
g.hello()