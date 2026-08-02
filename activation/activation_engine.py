from activation.assistant_name import get_assistant_name


class ActivationEngine:

    def __init__(self):

        self.assistant_name = get_assistant_name()

    def is_activated(self, text):

        text = text.lower()

        return self.assistant_name in text