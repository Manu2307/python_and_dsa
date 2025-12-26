

class Student:
    def __init__(self, m1, m2):
        self.m1 = m1
        self.m2 = m2

    def __add__(self, other):
        m1 = self.m1 + other.m1
        m2 = self.m2 + other.m2
        result = Student(m1, m2)
        return result


s1 = Student(1, 3)
s2 = Student(2, 4)
result = s1 + s2
print(result.m1)
print(result.m2)