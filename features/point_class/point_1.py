
""" With Getter Setter - Old & Non-Pythonic Way"""

class Point:
    def __init__(self, x, y):
        self._x = x     #non-public attribute
        self._y = y     #non-public attribute

    def get_x(self):
        return self._x

    def set_x(self, value):
        self._x = value

    def get_y(self):
        return self._y
    
    def set_y(self, value):
        self._y = value