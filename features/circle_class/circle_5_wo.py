# @property - Write only property

class Circle:
    def __init__(self, radius):
        self.radius = radius

    @property
    def radius(self):  
        raise AttributeError("radius is write-only property")

    @radius.setter  #radius: example of write-only property
    def radius(self, value):
        self._radius = value

    @property        #area: example of read-only property and computed property/attribute
    def area(self):
        area = 3.14159 * self._radius ** 2
        return f"${area:,.2f}"  #Class with auto-formatted attribute

