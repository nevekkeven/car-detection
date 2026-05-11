from src.object_detector import ObjectDetector

def main():
    img_path = "../assets/images/cars_od.jpg"
    video_path = "../assets/videos/Dodge_Dart_Run.mp4"
    object_detector = ObjectDetector(video_path, "output.mp4")
    object_detector.detect()

if __name__ == "__main__":
    main()