import cv2

import numpy as np

from ..window import Window
from ...components import GridLayout
from ...geometries import Point, Rectangle
from ...themes import GrayScaleTheme
from .components import FrameSlider, MaskButton, ScoreButton, ClassButton

class VideoDebuggerWindow(Window):
    def __init__(
        self,
        name: str,
        cap: cv2.VideoCapture
    ):
        super().__init__(name, GrayScaleTheme())
        self.frame_slider = FrameSlider(self.name, cap, self._on_frame_selected)
        self.score_button = ScoreButton(self.theme, Point(10, 10))
        self.mask_button = MaskButton(self.theme, Point(10, 600))
        self.class_button = ClassButton(self.theme, Point(10, 600))
        self.grid_layout = GridLayout(Rectangle(500, 500), self.theme.layout)
        self.grid_layout.position = Point(0, 0)
        self.grid_layout.components.extends([self.score_button, self.mask_button, self.class_button])
        self.components.extends([self.frame_slider, self.grid_layout])

    @property
    def is_playing_video(self):
        return not self.frame_slider.is_sliding()

    @property
    def show_score(self) -> bool:
        return self.score_button.state

    @property
    def show_mask(self) -> bool:
        return self.mask_button.state

    def set_frame_position(self, frame_position: int) -> None:
        self.frame_slider.set_position(frame_position)

    # Hooks
    def _on_frame_selected(self, frame: np.ndarray) -> None:
        self.show(frame)
