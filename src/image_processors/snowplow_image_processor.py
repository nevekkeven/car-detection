import numpy as np
from .core import object_drawer
from .image_processor import ImageProcessor
from ..area_cropper import AreaCropper
from .image_processor_options import ImageProcessorOptions
from ..object_predictor import ObjectPredictor

THRESHOLD = 0.8
AREA = 0.7
class SnowplowImageProcessor(ImageProcessor):
    def __init__(self):
        self.predictor = ObjectPredictor(threshold=THRESHOLD)
        self.area_cropper = AreaCropper(AREA)

    def process(self, img: np.ndarray, options: ImageProcessorOptions) -> np.ndarray:
        """
        img : numpy array RGB
        return : numpy RGB
        """
        roi = self.area_cropper.crop(img)

        boxes, classes, scores, masks = self.predictor.get_prediction_from_image(roi, options.show_mask)

        if options.show_score or options.show_class:
            object_drawer.draw_text(
                img=img,
                data=zip(boxes, classes, scores),
                show_score=options.show_score,
                show_class=options.show_class)

        if options.show_mask:
            object_drawer.draw_masks(img, masks)

        return img