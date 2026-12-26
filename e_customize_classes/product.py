#Basic Data Class

from dataclasses import dataclass
from math import sin, radians, sqrt
from typing import Any

@dataclass
class Product:
    name: Any
    price: float
    quantity: int = 0

    def total_cost(self):
        return self.price * self.quantity
