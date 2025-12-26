from abc import ABC, abstractmethod


class Car(ABC):
    @abstractmethod
    def engine(self):
        pass

class BMW(Car):
    def color(self):
        print("Black")
    def engine(self):
        pass

b = BMW()
b.color()
