from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from ..text_component import TextComponent

class Labelable:
    def __init__(self, label: "TextComponent", **kwargs):
        super().__init__(**kwargs)
        self._label = label

    @property
    def label(self) -> "TextComponent":
        return self._label

    @label.setter
    def label(self, value: "TextComponent"):
        self._label = value
        self._on_label_change(value)

    # Hooks *****
    def _on_label_change(self, value: "TextComponent"):
        pass
