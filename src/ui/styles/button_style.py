from dataclasses import dataclass
from typing import Tuple

@dataclass(frozen=True)
class ButtonStyle:
    background_color: Tuple[int, int, int]

