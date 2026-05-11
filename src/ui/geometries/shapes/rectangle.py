from dataclasses import dataclass
from .shape import Shape
from ..point import Point


@dataclass(frozen=True)
class Rectangle(Shape):
    def contains(self, point: Point):
        x, y = point.x, point.y
        x1, y1 = 0, 0
        x2, y2 = self.bottom_right

        if x < x1 or x > x2 or y < y1 or y > y2:
            return False

        return True