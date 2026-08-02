import customtkinter as ctk

# ---------- Theme ----------

APP_THEME = "dark"

COLOR_THEME = "blue"

FONT = "Segoe UI"

WINDOW_WIDTH = 520

WINDOW_HEIGHT = 420

BUTTON_WIDTH = 250

BUTTON_HEIGHT = 45


def apply_theme():

    ctk.set_appearance_mode(APP_THEME)

    ctk.set_default_color_theme(COLOR_THEME)