# explanation for @classmethod @Staticmethod and instance method
import math

class Pizza:
    def __init__(self, ingrediants, radius):
        self.ingrediants = ingrediants
        self.radius = radius

    def __repr__(self):
        return f'Pizza({self.ingrediants})'

    @classmethod
    def margherita(cls):
        return cls(['cheese','tomatoes'])

    @classmethod
    def prociutto(cls):
        return cls(['cheese','tomatoes','ham', 'mashroom'])

    @classmethod
    def margherita(cls):
        return cls(['cheese','tomatoes'])

    def area(self):
        return self._circle_area(self.radius)

    @staticmethod    #can be used as helper function
    def _circle_area(r):
        return r ** 2 * math.pi