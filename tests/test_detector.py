from wakeword.detector import WakeWordDetector

detector = WakeWordDetector()

detector.initialize()

result = detector.detect()

print(result)