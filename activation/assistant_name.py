from config.settings_manager import SettingsManager


def get_assistant_name():

    settings = SettingsManager()

    return settings.get("assistant_name", "Karen").lower()