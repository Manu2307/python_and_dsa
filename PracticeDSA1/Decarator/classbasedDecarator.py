class CustomDecarator:
    def __init__(self, func):
        self.func = func

    def __call__(self, *args, **kwargs):
        print(f"Addding {args}")
        return self.func(*args, **kwargs)




@CustomDecarator
def add(a, b):
    return a + b
print(add(3, 5))

