from typing import TYPE_CHECKING

from ....components import TextComponent, ToggleButtonComponent
from ....geometries import Point

if TYPE_CHECKING:
    from ....themes import Theme


class ScoreButton(ToggleButtonComponent):
    def __init__(self, theme: "Theme", top_left: Point):
        super().__init__(
            TextComponent("Score on", theme.text),
            TextComponent("Score off", theme.text),
            theme.button,
        )
        self.position = top_left
