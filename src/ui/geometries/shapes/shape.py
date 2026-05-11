from abc import ABC, abstractmethod
from dataclasses import dataclass

from ..point import Point

@dataclass(frozen=True)
class Shape(ABC):
    width: int
    height: int

    @property
    def bottom_right(self) -> Point:
        return Point(self.width, self.height)

    @abstractmethod
    def contains(self, point: Point) -> bool:
        pass