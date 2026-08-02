import time

from tools.tool_manager import ToolManager
from tools.register_tools import register_all_tools

manager = ToolManager()

register_all_tools(manager)

print("Mouse test starts in 5 seconds...")
time.sleep(5)

tests = [
    ("click", "Left Click"),
    ("double_click", "Double Click"),
    ("right_click", "Right Click"),
    ("scroll_up", "Scroll Up"),
    ("scroll_down", "Scroll Down")
]

for action, name in tests:

    print(f"\nTesting : {name}")

    result = manager.execute(
        "mouse",
        action=action
    )

    print(result)

    time.sleep(3)