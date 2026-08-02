from config.settings_manager import SettingsManager

settings = SettingsManager()

print(settings.get("assistant_name"))

settings.set("assistant_name", "Karen")

print(settings.get("assistant_name"))