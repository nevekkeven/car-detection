import numpy as np
import torch
from torchvision.models.detection import (
    fasterrcnn_resnet50_fpn,
    FasterRCNN_ResNet50_FPN_Weights, maskrcnn_resnet50_fpn, MaskRCNN_ResNet50_FPN_Weights
)
from PIL import Image

from .predictor import Predictor

class ObjectPredictor:

    def __init__(self, threshold=0.5):
        self.allowed_classes = {"car", "truck", "bus", "person"}
        self.threshold = threshold

        with_mask_weights = MaskRCNN_ResNet50_FPN_Weights.DEFAULT
        self.with_mask_predictor = Predictor(with_mask_weights, maskrcnn_resnet50_fpn(weights=with_mask_weights))

        no_mask_weights = FasterRCNN_ResNet50_FPN_Weights.DEFAULT
        self.no_mask_predictor = Predictor(no_mask_weights, fasterrcnn_resnet50_fpn(weights=no_mask_weights))

    def get_prediction_from_image(self, img: np.ndarray, use_masks: bool):
        predictor = self.with_mask_predictor if use_masks else self.no_mask_predictor
        pil_img = Image.fromarray(img)

        # Apply official preprocessing
        img_tensor = predictor.transform(pil_img)
        img_tensor = img_tensor.to(predictor.device)

        with torch.no_grad():
            prediction = predictor.model([img_tensor])[0]

        boxes = prediction["boxes"]
        labels = prediction["labels"]
        scores = prediction["scores"]

        # Masks only if enabled
        masks = prediction.get("masks") if use_masks else [None] * len(scores)

        final_boxes = []
        final_classes = []
        final_scores = []
        final_masks = []

        for box, label, score, mask in zip(boxes, labels, scores, masks):
            class_name = predictor.categories[label]
            if class_name not in self.allowed_classes:
                continue

            if score < self.threshold:
                continue

            final_boxes.append(box.int().tolist())
            final_classes.append(predictor.categories[label])
            final_scores.append(float(score))

            if use_masks:
                mask = (mask[0] >= 0.5)
                final_masks.append(mask.cpu().numpy())

        return final_boxes, final_classes, final_scores, final_masks