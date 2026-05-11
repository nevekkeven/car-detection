from dataclasses import dataclass

@dataclass()
class ImageProcessorOptions:
    show_score: bool
    show_class: bool
    show_mask: bool