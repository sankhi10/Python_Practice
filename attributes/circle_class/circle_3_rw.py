# Pythonic way: @property decorator - Read Write delete & diameter attribute
class Circle:
    def __init__(self, radius):
        self.radius = radius

    @radius
    def radius(self):
        return self._radius

    @radius.setter
    def radius(self, value):
        self._radius = float(value)

    @property       # Computed (read-only) property
    def diameter(self):
        return self.radius * 2

    @property
    def diameter(self, value):
        self.radius = value/2

    @radius.deleter
    def radius(self):
        del self.radius