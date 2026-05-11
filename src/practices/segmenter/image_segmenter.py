import torch
from PIL import Image
from torchvision.models.segmentation import FCN_ResNet101_Weights, fcn_resnet101, deeplabv3_resnet101, \
    DeepLabV3_ResNet101_Weights
import matplotlib.pyplot as plt
import numpy as np

from segmenter_model import SegmenterModel


class ImageSegmenter:
    def __init__(self, model):
        if model == SegmenterModel.DEEPLABV3_RES_NET_101:
            self.weights = DeepLabV3_ResNet101_Weights.DEFAULT
            self.model = deeplabv3_resnet101(weights=self.weights)
        else:
            self.weights = FCN_ResNet101_Weights.DEFAULT
            self.model = fcn_resnet101(weights=self.weights)

        self.model.eval()
        self.preprocess = self.weights.transforms()

    def segment(self, image_path, topk=5):
        img = Image.open(image_path)
        plt.imshow(img)
        plt.show()

        img_t = self.preprocess(img)
        batch_t = torch.unsqueeze(img_t, 0)

        with torch.no_grad():
            out = self.model(batch_t)["out"]

        print(out.shape)

        om = torch.argmax(out.squeeze(), dim=0).detach().cpu().numpy()
        print(om.shape)

        print(np.unique(om))

        rgb = self.decode_segmap(om)
        plt.imshow(rgb)
        plt.show()


    # Define the helper function
    def decode_segmap(self, image, nc=21):
        label_colors = np.array([(0, 0, 0),  # 0=background
                                 # 1=aeroplane, 2=bicycle, 3=bird, 4=boat, 5=bottle
                                 (128, 0, 0), (0, 128, 0), (128, 128, 0), (0, 0, 128), (128, 0, 128),
                                 # 6=bus, 7=car, 8=cat, 9=chair, 10=cow
                                 (0, 128, 128), (128, 128, 128), (64, 0, 0), (192, 0, 0), (64, 128, 0),
                                 # 11=dining table, 12=dog, 13=horse, 14=motorbike, 15=person
                                 (192, 128, 0), (64, 0, 128), (192, 0, 128), (64, 128, 128), (192, 128, 128),
                                 # 16=potted plant, 17=sheep, 18=sofa, 19=train, 20=tv/monitor
                                 (0, 64, 0), (128, 64, 0), (0, 192, 0), (128, 192, 0), (0, 64, 128)])
        r = np.zeros_like(image).astype(np.uint8)
        g = np.zeros_like(image).astype(np.uint8)
        b = np.zeros_like(image).astype(np.uint8)
        for l in range(0, nc):
            idx = image == l
            r[idx] = label_colors[l, 0]
            g[idx] = label_colors[l, 1]
            b[idx] = label_colors[l, 2]
        rgb = np.stack([r, g, b], axis=2)
        return rgb
