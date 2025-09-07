class Shape:
    def __init__(self, name):
        self.name = name

    def area(self):
        return None

class Rectangle(Shape):
    def __init__(self, width, height):
        super().__init__("Rectangle")
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

import math

class Circle(Shape):
    def __init__(self, radius):
        super().__init__("Circle")
        self.radius = radius

    def area(self):
        return math.pi * (self.radius ** 2)

def print_area(shape):
    print(f"{shape.name} area: {shape.area():.2f}")


# ობიექტები
rect = Rectangle(5, 10)
circle = Circle(7)


print_area(rect)
print_area(circle)

