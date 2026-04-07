from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
class Circle(Shape):
    def area(self):
        print("circle is of 3cm radius")
class Square(Shape):
    def area(self):
        print("square is of 20cm")
c=Circle()
s=Square()

c.area()
s.area()