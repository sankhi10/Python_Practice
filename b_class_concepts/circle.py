import math

class Circle:
    def __init__(self, radius):
        self._radius = radius

    @property
    def radius(self):
        return self._radius

    @radius.setter
    def radius(self, value):
        if not isinstance(value, int|float) or value <= 0:
            raise ValueError("Radius must be a positive number")
        self._radius = value

    def area(self):
        return math.pi * pow(self.radius, 2)

small = Circle(3)