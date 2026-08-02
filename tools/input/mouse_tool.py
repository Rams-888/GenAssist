import pyautogui

from tools.base_tool import BaseTool


class MouseTool(BaseTool):

    def __init__(self):

        super().__init__(
            name="mouse",
            description="Mouse control."
        )

    def execute(self, action):

        if action == "click":
            pyautogui.click()

        elif action == "double_click":
            pyautogui.doubleClick()

        elif action == "right_click":
            pyautogui.rightClick()

        elif action == "scroll_up":
            pyautogui.scroll(500)

        elif action == "scroll_down":
            pyautogui.scroll(-500)

        else:

            return {
                "success": False,
                "message": "Unknown mouse action.",
                "data": None
            }

        return {
            "success": True,
            "message": "Mouse action completed.",
            "data": action
        }