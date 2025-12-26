from functools import wraps

# def decorator(func):
#     @wraps(func)
#     def wrapper(*args, **kwargs):
#         print("Before Original Function")
#         result = func(*args, **kwargs)
#         print("After Original Function")
#         return result
#     return wrapper
#
# @decorator
# def say_hello(name, full_name):
#     print(f"Hello {name} - {full_name}")
#
#
# say_hello("Manoj", full_name="MANOJ KUMAR ANDHRAPU")


def decorator(func):
    def wrapper(input_text, *args, **kwargs):
        upper_case = input_text.upper()
        result = func(upper_case, *args, **kwargs)
        return result
    return wrapper

@decorator
def greet(name):
    print(name)

greet("manoj")


# decorator with arguments:
def required_role(role):
    def decorator(func):
        def wrapper(*args, **kwargs):
            if args.get("role") != role:
                raise PermissionError
            return func(*args, **kwargs)
        return wrapper
    return decorator


@required_role("admin")
def delete_user(user):
    print("User Deleted")

user = {"name": "manoj", "role": "admin"}
delete_user(user)
