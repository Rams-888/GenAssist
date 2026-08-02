import time

from tools.tool_manager import ToolManager
from tools.register_tools import register_all_tools


manager = ToolManager()

register_all_tools(manager)

print("Opening Notepad...")

manager.execute(
    "open_application",
    app="notepad.exe"
)

time.sleep(3)

print("Closing Notepad...")

result = manager.execute(
    "close_application",
    process="notepad.exe"
)

print(result)