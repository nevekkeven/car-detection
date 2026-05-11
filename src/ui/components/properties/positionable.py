from ...geometries import Point


class Positionable:
    def __init__(self):
        self._position: Point = Point(0, 0)

    @property
    def position(self) -> Point:
        return self._position

    @position.setter
    def position(self, value: Point) -> None:
        self._position = value
        self._on_position_change(value)

    # Hooks *****
    def _on_position_change(self, value: Point) -> None:
        pass