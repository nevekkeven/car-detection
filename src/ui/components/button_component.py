import cv2
from typing import TYPE_CHECKING

from ..geometries import Point, Rectangle
from ..styles import ButtonStyle
from .properties import Labelable
from .component import Component
from .core import EventHandler

if TYPE_CHECKING:
    from .text_component import TextComponent

class ButtonComponent(Labelable, Component):
    def __init__(self, label: "TextComponent", event_handler: EventHandler, style: ButtonStyle):
        super().__init__(
            label=label,
            shape=Rectangle(300, 100),
            event_handler=event_handler
        )
        self.components.append(label)
        self.style = style
        self._set_label_center()

    def draw_self(self, img):
        if self.position is None:
            return
        cv2.rectangle(img, (self.position[0], self.position[1]), (self.bottom_right[0], self.bottom_right[1]), self.style.background_color, -1)

    def _set_label_center(self):
        xt, yt = self.label.shape.bottom_right
        x = self.position.x + (self.shape.width - xt) // 2
        y = self.position.y + (self.shape.height + yt) // 2
        self.label.position = Point(x, y)

    # Hooks
    def _on_position_change(self, position: Point):
        super()._on_position_change(position)
        self._set_label_center()

    def _on_label_change(self, label: "TextComponent"):
        super()._on_label_change(label)
        self.components.pop()
        self.components.append(label)
        self._set_label_center()
