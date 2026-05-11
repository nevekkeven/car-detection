from src.capturers.video_capturer import VideoCapturer
from src.capturers.image_capturer import ImageCapturer
from src.image_processors import ImageProcessorOptions
from src.image_processors.snowplow_image_processor import SnowplowImageProcessor


class ObjectDetector:

    def __init__(
            self,
            file_path,
            output_path=None,
            show_ui: bool = True,
            processor_options: ImageProcessorOptions | None = None,
    ):
        img_processor = SnowplowImageProcessor()

        if file_path.endswith(".jpg"):
            self.capturer = ImageCapturer(img_processor, file_path, output_path)
        elif file_path.endswith(".mp4"):
            self.capturer = VideoCapturer(
                img_processor,
                file_path,
                output_path,
                show_ui=show_ui,
                processor_options=processor_options,
            )

    def detect(self):
        self.capturer.capture()
