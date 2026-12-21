"""
Validation of input date before:
- Storage - Acceptance
Required when accepting data from:
- Users - Untrusted inforation services
"""
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    @property
    def x(self):
        return self.x

    @x.setter
    def x(self, value):
        if value < 0:
            raise ValueError("x should be greater than zero")
        self.x = float(value)

    @property
    def y(self):
        return self.x
    
    @x.setter
    def y(self, value):
        if value < 0:
            raise ValueError("y should be greater than zero")
        self.y = float(value)
        