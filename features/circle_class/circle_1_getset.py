
# Getter Setter approach - Non Pythonic way
class Circle:
    def __init__(self, radius):
        self.radius = radius

    def get_radius(self, radius):
        return self.radius
    
    def set_radius(self, value):
        self.radius = value