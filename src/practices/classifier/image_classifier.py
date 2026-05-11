import torch
from torchvision.models import alexnet, AlexNet_Weights, resnet101, ResNet101_Weights
from PIL import Image
from classifier_model import ClassifierModel


class ImageClassifier:
    def __init__(self, model):
        # Charger les poids pré-entraînés
        if model == ClassifierModel.ALEX_NET:
            self.weights = AlexNet_Weights.DEFAULT
            self.model = alexnet(weights=self.weights)
        else:
            self.weights = ResNet101_Weights.DEFAULT
            self.model = resnet101(weights=self.weights)
        self.model.eval()

        # Récupérer les catégories ImageNet
        self.categories = self.weights.meta["categories"]

        # Préprocessing officiel
        self.preprocess = self.weights.transforms()

    def predict(self, image_path, topk=5):
        img = Image.open(image_path)

        img_t = self.preprocess(img)
        batch_t = torch.unsqueeze(img_t, 0)

        with torch.no_grad():
            out = self.model(batch_t)

        probabilities = torch.nn.functional.softmax(out[0], dim=0)

        top_prob, top_catid = torch.topk(probabilities, topk)

        results = []
        for i in range(top_prob.size(0)):
            results.append(
                (self.categories[top_catid[i]], top_prob[i].item() * 100)
            )

        return results