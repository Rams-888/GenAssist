from tools.tool_manager import ToolManager
from tools.register_tools import register_all_tools


manager = ToolManager()

register_all_tools(manager)

result = manager.execute(
    "open_application",
    app="notepad.exe"
)

print(result)