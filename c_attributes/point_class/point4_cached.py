# Caching Computed Attributes
"""
- Some Computed attributes used frequently
- Repeatedly computing them can be expensive
- Value can be cached in Non-public attribute.
"""
"""
input data mutabilty
- Unchanged input data: cache the computed value
- Changed input data: invalidate the cached value

"""

from time import sleep

class Circle:
    def __init__(self, radius):
        self.radius = radius
        self._diameter = None

    @property
    def diameter(self):
        if self._diameter is None:
            sleep(0.5)  #Simualte the costly computation
            self._diameter = self.radius * 2
        return self._diameter