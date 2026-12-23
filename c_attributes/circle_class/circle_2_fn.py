# Pythonic Way: property() function

class Circle:
    def __init__(self, radius):
        self._radius = radius

    def _get_radius(self):
        return self._radius

    def _set_radius(self, value):
        self._radius = value

    def _del_radius(self):
        del self._radius

    radius = property(fget=_get_radius, fset=_set_radius, fdel=_del_radius, doc="Pythonic way-built function")
