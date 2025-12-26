class Person:
    def __init__(self, name):
        self.name = name


p = Person("mani")
if hasattr(p, 'name'):
    print(getattr(p, 'name'))

if hasattr(p, 'age'):
    print(getattr(p, 'age'))
else:
    setattr(p, 'age', 10)
    print(hasattr(p, 'age'))
    print(getattr(p, 'age'))
