# @property - Write only property

class Circle:
    def __init__(self, radius):
        self.radius = radius

    @property
    def radius(self):
        raise AttributeError("radius is write-only property")

    @radius.setter
    def radius(self, value):
        self._radius = value

    def area(self):
        return 3.14159 * self._radius ** 2

