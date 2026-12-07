
class Point_gettersetter:
    def __init__(self, x, y):
        self._x = x
        self._y = y

    def get_x(self):
        return self._x

    def set_x(self, value):
        self._x = value

    def get_y(self):
            return self._y
    
    def set_y(self, value):
        self._y = value


class Point_Property_BuiltIn:
    def __init__(self, x, y):
        self._x = x
        self._y = y
     
    def get_x(self):
        return self._x
     
    def set_x(self, value):
        self._x = value
     
    def get_y(self):
        return self._y
         
    def set_y(self, value):
        self._y = value


class WriteCoordinateError(Exception):
    pass

class Point_Property_ReadOnly:
    def __init__(self, x, y):
        self._x = x
        self._y = y

    @property
    def x(self):
        return self._x

    @x.setter
    def x(self, value):
        raise WriteCoordinateError("Cannot set x coordinate")

    @property
    def y(self):
        return self._y

    @y.setter
    def y(self, value):
        raise WriteCoordinateError("Cannot set y coordinate")
    