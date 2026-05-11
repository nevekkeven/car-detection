import cv2
import numpy as np

from .component import Component
from ..geometries import Rectangle
from ..styles import TextStyle

class TextComponent(Component):
    def __init__(self, text: str, style: TextStyle):
        self.text = text
        self.style = style
        ((x, y), baseline) = self._get_size()
        super().__init__(Rectangle(x, y))

    def draw_self(self, img: np.ndarray):
        if self.position is None:
            return

        cv2.putText(
            img,
            self.text,
            tuple(self.position),
            self.style.font,
            self.style.scale,
            self.style.color,
            self.style.thickness,
        )

    def _get_size(self):
        return cv2.getTextSize(
            self.text,
            self.style.font,
            self.style.scale,
            self.style.thickness
        )
