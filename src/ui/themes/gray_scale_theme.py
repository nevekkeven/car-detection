import cv2

from .theme import Theme
from ..styles import ButtonStyle, TextStyle, LayoutStyle

class GrayScaleTheme(Theme):
    def __init__(self):
        super().__init__(
            ButtonStyle(
                background_color=(200, 200, 200)
            ),
            TextStyle(
                font=cv2.FONT_HERSHEY_SIMPLEX,
                scale=1,
                color=(0, 0, 0),
                thickness=3,
            ),
            LayoutStyle(
                padding=10,
                background_color=(255, 255, 255)
            ),
        )
