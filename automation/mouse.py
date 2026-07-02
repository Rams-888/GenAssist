import pyautogui

def move_left():
    pyautogui.moveRel(-100, 0, duration=0.2)

def move_right():
    pyautogui.moveRel(100, 0, duration=0.2)

def move_up():
    pyautogui.moveRel(0, -100, duration=0.2)

def move_down():
    pyautogui.moveRel(0, 100, duration=0.2)

def click():
    pyautogui.click()

def double_click():
    pyautogui.doubleClick()

def scroll_up():
    pyautogui.scroll(500)

def scroll_down():
    pyautogui.scroll(-500)