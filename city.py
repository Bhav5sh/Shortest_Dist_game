import math

class City:
    def __init__(self, x, y, name):
        self.x = x
        self.y = y
        self.name = name

    def distance_to(self, other_city):
        """Calculates the Euclidean distance to another city."""
        return math.sqrt((self.x - other_city.x)**2 + (self.y - other_city.y)**2)

    def __repr__(self):
        return f"{self.name} ({self.x}, {self.y})"
