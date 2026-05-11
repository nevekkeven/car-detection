from dataclasses import dataclass
from typing import Tuple


@dataclass(frozen=True)
class LayoutStyle:
    padding: int
    background_color: Tuple[int, int, int]

