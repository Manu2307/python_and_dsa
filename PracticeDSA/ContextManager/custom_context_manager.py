class CustomContextManager:
    def __enter__(self):
        print("Entered Context Manager")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Exited the Context Manager")
        if exc_type:
            print(f"Exception: {exc_val}")

with CustomContextManager() as cem:
    print("Inside the block")