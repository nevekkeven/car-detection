from typing import TYPE_CHECKING

from ..styles import ButtonStyle
from .button_component import ButtonComponent
from .core import EventHandler

if TYPE_CHECKING:
    from . import TextComponent

class ToggleButtonComponent(ButtonComponent):
    def __init__(
            self,
            label_on: "TextComponent",
            label_off: "TextComponent",
            style: ButtonStyle,
            default_value=False,
    ):
        self.state = default_value
        self.label_on = label_on
        self.label_off = label_off

        current_label = self.label_on if default_value else self.label_off
        event_handler = EventHandler(left_click=self.generate_on_click())
        super().__init__(current_label, event_handler, style)

    def generate_on_click(self):
        def on_click():
            self.state = not self.state
            if self.state:
                self.label = self.label_on
                self.on_toggle_on()
            else:
                self.label = self.label_off
                self.on_toggle_off()
        return on_click

    # Hooks
    def on_toggle_on(self) -> None:
        pass

    def on_toggle_off(self) -> None:
        pass
