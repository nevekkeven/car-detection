import cv2
from ..ui import VideoDebuggerWindow
from ..image_processors import ImageProcessor,ImageProcessorOptions
from .capturer import Capturer

class VideoCapturer(Capturer):

    def __init__(
        self,
        image_processor: ImageProcessor,
        video_path: str,
        output_path: str,
        show_ui: bool = True,
        processor_options: ImageProcessorOptions | None = None,
    ):
        if not show_ui and not output_path:
            raise ValueError("output_path is required when show_ui is False")

        self.image_processor = image_processor
        self.cap = cv2.VideoCapture(video_path)
        self.writer = self._get_video_writer(output_path)
        self.show_ui = show_ui
        self.processor_options = processor_options or ImageProcessorOptions(
            show_class=False,
            show_score=False,
            show_mask=False
        )

        self.window = VideoDebuggerWindow("Detection", self.cap) if self.show_ui else None

    def capture(self) -> None:
        try:
            while True:
                if self.show_ui and not self.window.is_playing_video:
                    cv2.waitKey(1)
                    continue

                output_frame = self._next_frame()

                if output_frame is None:
                    break

                self._write_frame(output_frame)

                if self.show_ui:
                    if not self._handle_ui(output_frame):
                        break

        finally:
            self._release()

    def _next_frame(self):
        ret, frame = self.cap.read()

        if not ret:
            return None

        return self._process_frame(frame)

    def _write_frame(self, frame) -> None:
        if self.writer:
            self.writer.write(frame)

    def _handle_ui(self, frame) -> bool:
        self.window.show(frame)

        current_frame = int(self.cap.get(cv2.CAP_PROP_POS_FRAMES))
        self.window.set_frame_position(current_frame)

        return not (cv2.waitKey(1) & 0xFF == 27)

    def _get_video_writer(self, output_path):
        if not output_path:
            return None
        fourcc = cv2.VideoWriter.fourcc(*'mp4v')
        fps = int(self.cap.get(cv2.CAP_PROP_FPS))
        width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        writer = cv2.VideoWriter(output_path, fourcc, fps, (width, height))

        if not writer.isOpened():
            raise RuntimeError(f"Unable to open video writer: {output_path}")

        return writer

    def _process_frame(self, frame):
        img = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img = self.image_processor.process(
            img,
            self._get_processor_options()
        )
        return cv2.cvtColor(img, cv2.COLOR_RGB2BGR)

    def _get_processor_options(self):
        if not self.show_ui:
            return self.processor_options

        return ImageProcessorOptions(
            show_class=False,
            show_score=self.window.show_score,
            show_mask=self.window.show_mask
        )

    def _release(self):
        self.cap.release()

        if self.writer:
            self.writer.release()

        if self.show_ui:
            cv2.destroyAllWindows()
