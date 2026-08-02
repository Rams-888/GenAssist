from wakeword.state import AssistantState
from wakeword.detector import WakeWordDetector


class WakeWordEngine:

    def __init__(self):

        self.state = AssistantState.WAITING_FOR_WAKE_WORD

        self.detector = WakeWordDetector()

        self.detector.initialize()

    def change_state(self, new_state):

        print(
            f"\nState Changed: {self.state.value} → {new_state.value}"
        )

        self.state = new_state

    def get_state(self):

        return self.state

    def wait(self):

        print("\nAssistant is waiting...")

        detected = self.detector.detect()

        return detected