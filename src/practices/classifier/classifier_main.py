from image_classifier import ImageClassifier
from classifier_model import ClassifierModel

def main():
    classifier = ImageClassifier(ClassifierModel.ALEX_NET)
    results = classifier.predict("images/DogLoup.jpg")
    for label, prob in results:
        print(f"{label}: {prob:.2f}%")

    classifier = ImageClassifier(ClassifierModel.RES_NET)
    results = classifier.predict("images/DogLoup.jpg")
    for label, prob in results:
        print(f"{label}: {prob:.2f}%")

if __name__ == "__main__":
    main()