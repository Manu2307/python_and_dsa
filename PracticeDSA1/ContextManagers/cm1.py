#class based



class CustomContextManager:
    def __enter__(self):
        print("entered")
        return self
    def __exit__(self, exc_type, exc_val, exc_tb):
        print("closed")



with CustomContextManager():
    print("inside")



#using contextlib


# from contextlib import contextmanager

# @contextmanager
def demo():
    print("entered")
    yield
    print("closed")

with demo():
    print("inside")



"""
✅ Why use yield in a context manager?
When using @contextmanager, the yield keyword splits the function into two parts:

Before yield — this is the setup part (e.g., opening a file, connecting to DB)

After yield — this is the cleanup part (e.g., closing file, releasing connection)

So yield is the point where the with block runs.

🔹 Why is it just yield with nothing?
Because in this example:

python
Copy
Edit
@contextmanager
def demo():
    print("Before")   # Setup
    yield             # Control passes to the `with` block here
    print("After")    # Cleanup
You're not passing any resource to the with block.

So no need to yield a value.

You're just printing messages — it's a simple demo.
"""