"""
Signleton

Singleton Pattern ensures that the class returns same instance whenever it called
use case : say for suppose, if you wanna maintain same database connection throughout the application
"""



class SingletonExample:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance



s = SingletonExample()
s1 = SingletonExample()
print(s is s1)