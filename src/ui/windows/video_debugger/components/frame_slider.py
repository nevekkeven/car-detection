import time
import cv2
from collections.abc import Callable

import numpy as np

from ....components import Component
from ....geometries import Point, Rectangle

TRACKBAR_NAME = "Frame"
SLIDER_DELAY = 2

class FrameSlider(Component):
    def contains(self, point: Point) -> bool:
        return False # cv2.Trackbar already handle interaction

    def draw_self(self, img) -> None:
        pass # cv2.Trackbar is outside of image

    def __init__(self, window_name: str, cap: cv2.VideoCapture, on_frame_selected: Callable[[np.ndarray], None]):
        super().__init__(Rectangle(0, 0))
        self._window_name = window_name
        self._cap = cap
        self._on_frame_selected = on_frame_selected
        self._skip_event = False
        self._last_slider_time = 0

        frame_count = int(self._cap.get(cv2.CAP_PROP_FRAME_COUNT))
        cv2.createTrackbar(TRACKBAR_NAME, self._window_name, 0, frame_count - 1, self._on_position_change)

    def is_sliding(self) -> bool:
        now = time.time()
        return now - self._last_slider_time < SLIDER_DELAY

    def set_position(self, val, prevent_event = True) -> None:
        if prevent_event:
            self._skip_event = True
        cv2.setTrackbarPos(TRACKBAR_NAME, self._window_name, val)

    def _peek(self) -> np.ndarray | None: # get next frame without moving cursor
        current_pos = self._cap.get(cv2.CAP_PROP_POS_FRAMES)
        ret, frame = self._cap.read()
        self._cap.set(cv2.CAP_PROP_POS_FRAMES, current_pos)
        if not ret:
            return None
        return frame

    # Hooks
    def _on_position_change(self, val) -> None:
        if self._skip_event:
            self._skip_event = False
            return
        self._last_slider_time = time.time()
        self._cap.set(cv2.CAP_PROP_POS_FRAMES, val)
        frame = self._peek()
        if frame is None:
            return
        self._on_frame_selected(frame)