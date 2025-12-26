"""
Open for extension, closed for modification
"""

from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass



class Circle(Shape):
    def __init__(self, raidus):
        self.radius = raidus

    def area(self):
        return 3.14 * self.radius ** 2



class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side * self.side



s = Square(4)
print(s.area())
