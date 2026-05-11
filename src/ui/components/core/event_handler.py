from typing import Callable

def _noop() -> None:
    pass

class EventHandler:
    def __init__(self, *, left_click: Callable[[], None] = _noop) -> None:
        self.left_click = left_click