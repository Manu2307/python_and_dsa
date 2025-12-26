# def CustomDecarator(func):
#     def wrapper(a, b):
#         print(f"adding {a} and {b}")
#         return func(a, b)
#     return wrapper
#
#
#
# @CustomDecarator
# def add(a, b):
#     return a + b
#
#
# print(add(3, 5))
#


def decorator(func):
    def wrapper(*args, **kwargs):
        print("Before original function")
        result = func(*args, **kwargs)
        print("after original function")
        return result
    return wrapper

@decorator
def my_method(my_name):
    print(f"{my_name}")


my_method("manoj")