import torch


class Predictor:
    def __init__(self, weights, model):
        self.weights = weights
        self.model = model

        self.model.eval()

        # Automatic preprocessing from weights
        self.transform = weights.transforms()

        # Class names
        self.categories = weights.meta["categories"]

        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        model.to(self.device)