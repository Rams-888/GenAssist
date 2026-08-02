import pyautogui

from tools.base_tool import BaseTool


class KeyboardTool(BaseTool):

    def __init__(self):

        super().__init__(
            name="keyboard",
            description="Keyboard control."
        )

    def execute(self, action, text=""):
        print("KeyboardTool execute called")
        print(action)
        print(text)

        if action == "type":

            pyautogui.write(text)

        elif action == "enter":

            pyautogui.press("enter")

        elif action == "copy":

            pyautogui.hotkey("ctrl", "c")

        elif action == "paste":

            pyautogui.hotkey("ctrl", "v")

        elif action == "cut":

            pyautogui.hotkey("ctrl", "x")

        elif action == "undo":

            pyautogui.hotkey("ctrl", "z")

        elif action == "select_all":

            pyautogui.hotkey("ctrl", "a")

        else:

            return {
                "success": False,
                "message": "Unknown keyboard action.",
                "data": None
            }

        return {
            "success": True,
            "message": "Keyboard action completed.",
            "data": action
        }