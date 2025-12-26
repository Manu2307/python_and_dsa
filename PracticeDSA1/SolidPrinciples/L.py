"""
L stands for Liskov's substitution Principle

Subclasses should be substitutable for the parent classes
"""





class Bird:
    def fly(self):
        print("flying")



class Pigeon(Bird):
    def fly(self):
        print("pigions can fly")



def make_it_fly(bird):
    bird.fly()


make_it_fly(Pigeon())