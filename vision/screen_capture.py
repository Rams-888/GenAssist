import pyautogui


class ScreenCapture:

    def capture(self, filename="screen.png"):

        screenshot = pyautogui.screenshot()

        screenshot.save(filename)

        return filename