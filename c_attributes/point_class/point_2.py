# Using @property - That is Pythonic way

class Point:
    def __init__(self, x, y):
        self.x = x;
        self.y = y;

    @property
    def x(self):
        return self.x

    @x.setter
    def x(self, value):
        self.x = value

    @x.deleter
    def x(self):
        del x

    @property
    def y(self):
        return self.y
    
    @y.setter
    def y(self, value):
        self.y = value

    @y.deleter
    def y(self):
        del y
