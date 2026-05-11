from typing import TYPE_CHECKING

from ....components import TextComponent, ToggleButtonComponent
from ....geometries import Point

if TYPE_CHECKING:
    from ....themes import Theme


class MaskButton(ToggleButtonComponent):
    def __init__(self, theme: "Theme", top_left: Point):
        super().__init__(
            TextComponent("Mask on", theme.text),
            TextComponent("Mask off", theme.text),
            theme.button,
        )
        self.position = top_left
