
#Read Write Delete Properties Attribute
class Circle_property_decorator:
    def __init__(self, radius):
        self.radius = radius

    @property
    def radius(self):
        print("Get radius")
        return self._radius
    
    @radius.setter
    def radius(self, value):
        print("Set Radius")
        self._radius = float(value)

    @radius.deleter
    def radius(self):
        print("Delete radius!")
        del self._radius

    @property
    def diameter(self):
        return self.radius * 2

    @diameter.setter
    def diameter(self, value):
        self.radius = value / 2


class Circle_property_builtin:
    def __init__(self, radius):
        self._radius = radius

    def _get_radius(self):
        print("Get radius")
        return self._radius

    def _set_radius(self, value):
        print("Set Radius")
        self._radius = value

    def _del_radius(self):
        print("Delete radius!")
        del self._radius

    #class attribute
    radius = property(
        fget=_get_radius,
        fset=_set_radius,
        fdel=_del_radius,
        doc="The radius property."
    )

