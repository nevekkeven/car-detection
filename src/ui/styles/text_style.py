from dataclasses import dataclass
from typing import Tuple

@dataclass(frozen=True)
class TextStyle:
    font: int
    scale: float
    color: Tuple[int, int, int]
    thickness: int

