import pyautogui

# Type text
def type_text(text):
    pyautogui.write(text, interval=0.05)

# Keyboard keys
def press_enter():
    pyautogui.press("enter")

def press_tab():
    pyautogui.press("tab")

def press_backspace():
    pyautogui.press("backspace")

def press_space():
    pyautogui.press("space")

# Arrow keys
def press_up():
    pyautogui.press("up")

def press_down():
    pyautogui.press("down")

def press_left():
    pyautogui.press("left")

def press_right():
    pyautogui.press("right")

# Keyboard shortcuts
def copy():
    pyautogui.hotkey("ctrl", "c")

def paste():
    pyautogui.hotkey("ctrl", "v")

def cut():
    pyautogui.hotkey("ctrl", "x")

def undo():
    pyautogui.hotkey("ctrl", "z")

def save():
    pyautogui.hotkey("ctrl", "s")

def select_all():
    pyautogui.hotkey("ctrl", "a")