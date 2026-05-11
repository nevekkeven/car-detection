from abc import ABC

from ..styles import ButtonStyle, TextStyle, LayoutStyle


class Theme(ABC):
    def __init__(self, button_style: ButtonStyle, text_style: TextStyle, layout_style: LayoutStyle):
        self.button = button_style
        self.text = text_style
        self.layout = layout_style