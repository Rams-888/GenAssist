from vision.screen_capture import ScreenCapture
from vision.image_analyzer import ImageAnalyzer


class VisionManager:

    def __init__(self):

        self.capture = ScreenCapture()

        self.analyzer = ImageAnalyzer()

    def ask(self, question):

        image = self.capture.capture()

        return self.analyzer.analyze(
            image,
            question
        )