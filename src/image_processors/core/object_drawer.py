import numpy as np
import cv2

def draw_boxes(img, data):
    for box, cls, score in data:
        x1, y1, x2, y2 = box

        cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)


def draw_text(img, data, show_score = False, show_class = False):
    for box, cls, score in data:
        x1, y1, x2, y2 = box

        parts = []
        if show_class:
            parts.append(str(cls))
        if show_score:
            parts.append(f"{score:.2f}")
        label = " ".join(parts)

        cv2.putText(img, label, (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1.0, (255, 255, 0), 2)

def draw_masks(img, masks):
    for mask in masks:
        color = np.array([255, 255, 0], dtype=np.uint8)

        h_mask, w_mask = mask.shape

        for c in range(3):
            img[0:h_mask, :, c] = np.where(
                mask,
                img[0:h_mask, :, c] * 0.5 + color[c] * 0.5,
                img[0:h_mask, :, c]
            )