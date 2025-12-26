from contextlib import contextmanager

@contextmanager
def my_context():
    print("Entered")
    yield
    print("Exited")


with my_context() as mc:
    print("Inside")