import cv2

from ..components import Component
from ..themes import Theme
from ..geometries import Point, Rectangle


class Window(Component):
    def __init__(self, name, theme: Theme, components:list[Component] = None):
        super().__init__(Rectangle(1280, 720))
        self.name = name
        self.theme = theme
        self.components.extends(components if components is not None else [])
        cv2.namedWindow(self.name, cv2.WINDOW_NORMAL)
        cv2.resizeWindow(self.name, 1280, 720)
        cv2.setMouseCallback(self.name, self._on_mouse)

    def show(self, img):
        self.draw_children(img)
        cv2.imshow(self.name, img)

    # Hooks
    def _on_mouse(self, event, x, y, flags, param):
        for component in self.get_all_components():
            if not component.contains(Point(x, y)):
                continue
            if event == cv2.EVENT_LBUTTONDOWN and component.event_handler.left_click is not None:
                component.event_handler.left_click()