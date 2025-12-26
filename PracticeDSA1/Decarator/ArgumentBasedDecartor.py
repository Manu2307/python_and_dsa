def customDecarator(n):
    def wrapper(func):
        def inner(a, b):
            print(f"Adding {a} and {b} to do {n} sum")
            return func(a, b)
        return inner
    return wrapper



@customDecarator(2)
def add(a, b):
    return a +  b
print(add(4, 5))