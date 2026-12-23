
class Rectangle:

    count = 0

    def __init__(self, width, height):
        #Rectangle.count += 1.  #one way of calling class attribute
        self.width = width
        self.height = height
        #another way of calling class attribute
        self.__class__.count

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)