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
        return self._x

    @x.setter
    def x(self, value):
        try:
            self._x = float(value)
            print("Validated!")
        except ValueError:
            raise ValueError("'x' must be a number") from None
        
    @property
    def y(self):
        return self._y
    
    @x.setter
    def y(self, value):
        try:
            self._y = float(value)
            print("Validated!")
        except ValueError:
            raise ValueError("'y' must be a number") from None

"""
- property() leads to repetation for each attribute
- repetition breaks DRY principles
- Abstract out repetative logic using Descriptor

"""