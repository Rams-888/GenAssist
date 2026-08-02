class WakeWordDetector:

    def __init__(self):
        self.initialized = False

    def initialize(self):
        """
        Initialize the wake word engine.
        """
        self.initialized = True
        print("Wake Word Detector Initialized")

    def detect(self):
        """
        Wait for wake word.
        (Actual Porcupine integration will come next.)
        """
        print("Waiting for wake word...")
        return False