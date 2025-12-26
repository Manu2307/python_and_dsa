from Decarator.ArgumentBasedDecartor import customDecarator


class CustomDecartor1:
    def __init__(self, func):
        self.func = func

    def __call__(self, *args, **kwargs):
        print(f"Adding {args}")
        return self.func(*args, **kwargs)

@CustomDecartor1
def add(a, b):
    return a + b


print(add(3, 4))