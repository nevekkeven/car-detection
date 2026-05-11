import numpy as np
import cv2

class AreaCropper:
    def __init__(self, ratio):
        self.ration = ratio

    def crop(self, img: np.ndarray) -> np.ndarray:
        """
        img : numpy array RGB
        return : numpy RGB
        """
        height, width = img.shape[:2]

        # Keep top ratio
        roi = img[0:int(height * self.ration), :]

        return roi

    def add_mask(self, img: np.ndarray):
        """
        img : numpy array RGB
        return : numpy RGB
        """
        height, width = img.shape[:2]
        mask = np.ones_like(img, dtype=np.uint8) * 255

        # Hide bottom
        mask[int(height * self.ration):height, :] = 0

        # Apply mask
        img = cv2.bitwise_and(img, mask)

        return img