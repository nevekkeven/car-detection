from abc import ABC, abstractmethod
import numpy as np

from .image_processor_options import ImageProcessorOptions


class ImageProcessor(ABC):
    @abstractmethod
    def process(self, img: np.ndarray, options: ImageProcessorOptions) -> np.ndarray:
        pass