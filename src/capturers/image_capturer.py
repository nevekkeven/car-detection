import cv2
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

from ..image_processors import ImageProcessor, ImageProcessorOptions
from .capturer import Capturer

class ImageCapturer(Capturer):

    def __init__(self,
        image_processor: ImageProcessor,
        img_path: str,
        output_path: str,
        show_ui: bool = True,
        processor_options: ImageProcessorOptions | None = None,
    ):
        self.image_processor = image_processor
        self.img = Image.open(img_path)
        self.output_path = output_path
        self.show_ui = show_ui
        self.processor_options = processor_options or ImageProcessorOptions(False, False)

    def capture(self) -> None:
        img = np.array(self.img.convert("RGB"))
        img = self.image_processor.process(img, self.processor_options)
        if self.show_ui:
            self._handle_ui(img)
        if self.output_path:
            self._write_frame(img)

    def _handle_ui(self, frame) -> None:
        plt.figure(figsize=(12, 8))
        plt.imshow(frame)
        plt.axis("off")
        plt.show()

    def _write_frame(self, frame) -> None:
        cv2.imwrite("debug_frame.png", frame)