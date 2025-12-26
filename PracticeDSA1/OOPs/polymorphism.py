#ducktyping
class Duck:
    def speak(self):
        print("it can speak")
    def swim(self):
        print("it can swim")
    def eat(self):
        print("it can eat")

class Person:
    def speak(self):
        print("he can speak")

    def swim(self):
        print("he can swim")

    def eat(self):
        print("he can eat")


def speak_method(obj):
    obj.speak()


d = Duck()
p = Person()
speak_method(d)
speak_method(p)
