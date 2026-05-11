from abc import ABC
from typing import Iterator

import numpy as np

from ..geometries import Point, Shape
from .core import ComponentContainer, EventHandler
from .properties import Positionable

class Component(Positionable, ABC):
    def __init__(self, shape: Shape, event_handler: EventHandler | None = None):
        super().__init__()
        self.components: ComponentContainer = ComponentContainer()
        self.components.add_listener(self._on_components_change)
        self.shape = shape
        self.event_handler = event_handler or EventHandler()

    def get_all_components(self) -> Iterator["Component"]:
        yield self
        for component in self.components:
            yield from component.get_all_components()

    @property
    def bottom_right(self) -> Point:
        return self.position + self.shape.bottom_right

    def contains(self, point: Point) -> bool:
        return self.shape.contains(point - self.position)

    def draw(self, img: np.ndarray) -> None:
        self.draw_self(img)
        self.draw_children(img)

    def draw_self(self, img: np.ndarray) -> None:
        pass

    def draw_children(self, img: np.ndarray) -> None:
        for component in self.components:
            component.draw(img)

    # Hooks
    def _on_components_change(self) -> None:
        pass
