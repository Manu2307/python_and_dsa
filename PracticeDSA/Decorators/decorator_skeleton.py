def decorator(func):
    def wrapper(*args, **kwargs):
        # code before actual method
        result = func(*args, **kwargs)
        # code after actual method
        return result
    return wrapper
