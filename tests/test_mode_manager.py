from modes.mode_manager import ModeManager, AssistantMode

manager = ModeManager()

print(manager.get_mode())

manager.set_mode(AssistantMode.CONVERSATION)

print(manager.get_mode())

manager.set_mode(AssistantMode.ASSISTANT)

print(manager.get_mode())