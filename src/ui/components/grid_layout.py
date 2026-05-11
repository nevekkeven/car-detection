from math import floor

import cv2

from ..geometries import Point, Rectangle
from ..components import Component
from ..styles import LayoutStyle

class GridLayout(Component):
    def __init__(self, rectangle: Rectangle, style: LayoutStyle):
        super().__init__(rectangle)
        self.style = style

    def draw_self(self, img):
        cv2.rectangle(
            img=img,
            pt1=(self.position.x, self.position.y),
            pt2=(self.bottom_right.x, self.bottom_right.y),
            color=self.style.background_color,
            thickness=-1,
        )

    def _reposition_components(self):
        if len(self.components) == 0:
            return

        max_width = max([component.shape.width for component in self.components])
        max_height = max([component.shape.height for component in self.components])
        max_per_row = max(1, floor((self.shape.width - self.style.padding) / (max_width + self.style.padding)))

        current_row = 0
        current_column = 0
        for component in self.components:
            component.position = Point(self.position.x + self.style.padding + current_column * (max_width + self.style.padding),
                                         self.position.y + self.style.padding + current_row * (max_height + self.style.padding))

            current_column += 1
            if current_column == max_per_row:
                current_column = 0
                current_row += 1

    # Hooks
    def _on_components_change(self):
        self._reposition_components()

    def _on_position_change(self, value: Point) -> None:
        self._reposition_components()
