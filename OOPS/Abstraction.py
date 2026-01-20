from abc import ABC, abstractmethod

class shape(ABC):
    @abstractmethod
    def area(self):
        pass

class circle(shape):
    def area(self):
        print("Area of square")

class square(shape):
    def area(self):
        print("area of square")

s = square()
c = circle()

s.area()
c.area()