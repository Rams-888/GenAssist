from activation.assistant_name import get_assistant_name


class CommandProcessor:

    def __init__(self):

        self.assistant_name = get_assistant_name()

    def extract_command(self, text):

        text = text.strip()

        lower_text = text.lower()

        name = self.assistant_name.lower()

        # Remove "hey "
        if lower_text.startswith("hey "):
            text = text[4:]
            lower_text = text.lower()

        # Remove assistant name
        if lower_text.startswith(name):

            text = text[len(name):]

        return text.strip(" ,")