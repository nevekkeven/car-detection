from pathlib import Path

from src.object_detector import ObjectDetector


PROJECT_ROOT = Path(__file__).resolve().parent.parent

def main():
    img_path = PROJECT_ROOT / "assets" / "images" / "cars_od.jpg"
    video_path = PROJECT_ROOT / "assets" / "videos" / "Dodge_Dart_Run.mp4"
    output_path = PROJECT_ROOT / "output.mp4"

    object_detector = ObjectDetector(str(video_path), str(output_path))
    object_detector.detect()

if __name__ == "__main__":
    main()
