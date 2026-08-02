from enum import Enum

from config.settings_manager import SettingsManager


class AssistantMode(Enum):

    WAKE = "WAKE"
    CONVERSATION = "CONVERSATION"
    ASSISTANT = "ASSISTANT"


class ModeManager:

    def __init__(self):

        self.settings = SettingsManager()

        saved_mode = self.settings.get("mode", "WAKE")

        try:

            self.mode = AssistantMode(saved_mode)

        except ValueError:

            self.mode = AssistantMode.WAKE

    def set_mode(self, mode):

        if isinstance(mode, AssistantMode):

            self.mode = mode

            self.settings.set("mode", mode.value)

        else:

            raise ValueError("Invalid Assistant Mode")

    def get_mode(self):

        return self.mode