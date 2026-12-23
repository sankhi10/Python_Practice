
class Point:
    """A 2D point with x and y coordinates."""

    def __init__(self, x, y):
        """Initialize x and y coordinates as floats."""
        self.x = float(x)
        self.y = float(y)

    @classmethod
    def from_tuple(cls, coords):
        """Create a Point from an (x, y) tuple."""
        return cls(coords[0], coords[1])

    @classmethod
    def from_string(cls, text):
        """Create a Point from an 'x,y' string."""
        x, y = text.split(",")
        return cls(x, y)