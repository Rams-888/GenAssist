import json
import os
import sys
from copy import deepcopy


DEFAULT_SETTINGS = {
    "assistant_name": "Karen",
    "user_name": "User",
    "first_run": False,

    "mode": "WAKE",
    "conversation_timeout": 20,
    "theme": "dark",

    "startup": {
        "auto_start": False,
        "start_minimized": False,
        "voice_activation": True,
        "floating_widget": False
    },

    "automation": {
        "level": "CONFIRM"
    }
}


class SettingsManager:

    def __init__(self):

        self.config_path = self.get_config_path()

        self.settings = self.load()

    # -------------------------------------------------

    def get_config_path(self):

        if getattr(sys, "frozen", False):
            base_path = os.path.dirname(sys.executable)
        else:
            base_path = os.getcwd()

        config_folder = os.path.join(base_path, "config")

        os.makedirs(config_folder, exist_ok=True)

        return os.path.join(config_folder, "config.json")

    # -------------------------------------------------

    def merge_defaults(self, defaults, current):

        for key, value in defaults.items():

            if key not in current:

                current[key] = deepcopy(value)

            elif isinstance(value, dict) and isinstance(current[key], dict):

                self.merge_defaults(value, current[key])

        return current

    # -------------------------------------------------

    def load(self):

        if not os.path.exists(self.config_path):

            self.save(deepcopy(DEFAULT_SETTINGS))

            return deepcopy(DEFAULT_SETTINGS)

        with open(self.config_path, "r", encoding="utf-8") as file:

            data = json.load(file)

        data = self.merge_defaults(DEFAULT_SETTINGS, data)

        self.save(data)

        return data

    # -------------------------------------------------

    def save(self, data=None):

        if data is not None:

            self.settings = data

        with open(self.config_path, "w", encoding="utf-8") as file:

            json.dump(self.settings, file, indent=4)

    # -------------------------------------------------

    def get(self, key, default=None):

        return self.settings.get(key, default)

    # -------------------------------------------------

    def set(self, key, value):

        self.settings[key] = value

        self.save()