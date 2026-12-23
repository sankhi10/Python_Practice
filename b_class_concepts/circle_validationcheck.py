class CircleValidationAtSetterTime:
    def __init__(self, radius):
        self._radius = radius

    @property
    def radius(self):
        return self._radius

    @radius.setter
    def radius(self, value):
        if not isinstance(value, (int, float)) or value <= 0:
            raise ValueError("positive number expected")
        self._radius = value


class CircleValidationAtBothTime:
    def __init__(self, radius):
        self.radius = radius  # no underscore, so this calls the setter

    @property
    def radius(self):
        return self._radius

    @radius.setter
    def radius(self, value):
        if not isinstance(value, (int, float)) or value <= 0:
            raise ValueError("positive number expected")
        self._radius = value