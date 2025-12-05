'''
| Concept: Function Overriding
Q4. Create a class Shape with a method area().
Create subclasses Circle , Rectangle, and Triangle that override the area() method.
'''

from abc import ABC, abstractmethod

# parent class
class Shape(ABC):
    @abstractmethod
    def area(self):
        return 0   
    
# -------------- Circle -------------
class Circle(Shape):
    def __init__(self, radious):
        self.radius = radious

    def area(self):
        return 3.14 * (self.radius * self.radius)
    
# -------------- Rectangle -------------
class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width
    
# -------------- Triangle -------------
class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * (self.base * self.height)


c1 = Circle(5)
r1 = Rectangle(4, 7)
t1 = Triangle(6, 10)

print("Area of Circle : ", c1.area())
print("Area of Rectangle : ", r1.area())
print("Area of Triangle : ", t1.area())
