import tkinter as tk
from tkinter import messagebox
import json
import os

# ------------------------------
# Configuration
# ------------------------------

CONFIG_FOLDER = "config"
CONFIG_FILE = os.path.join(CONFIG_FOLDER, "config.json")


# ------------------------------
# Save Configuration
# ------------------------------

def save_config():

    assistant_name = assistant_entry.get().strip()
    user_name = user_entry.get().strip()

    auto_start = auto_var.get()

    if assistant_name == "":
        messagebox.showerror("Error", "Please enter an assistant name.")
        return

    if user_name == "":
        messagebox.showerror("Error", "Please enter your name.")
        return

    config = {

        "assistant_name": assistant_name,
        "user_name": user_name,
        "auto_start": bool(auto_start),
        "first_run": False

    }

    os.makedirs(CONFIG_FOLDER, exist_ok=True)

    with open(CONFIG_FILE, "w") as file:
        json.dump(config, file, indent=4)

    messagebox.showinfo(
        "Success",
        f"{assistant_name} is ready to assist you!"
    )

    window.destroy()


# ------------------------------
# GUI
# ------------------------------

window = tk.Tk()

window.title("GenAssist - First Time Setup")

window.geometry("450x350")

window.resizable(False, False)

# Heading

title = tk.Label(
    window,
    text="Welcome to GenAssist",
    font=("Arial", 18, "bold")
)

title.pack(pady=15)

subtitle = tk.Label(
    window,
    text="Let's personalize your assistant.",
    font=("Arial", 11)
)

subtitle.pack(pady=5)

# Assistant Name

tk.Label(
    window,
    text="What would you like to call your assistant?"
).pack()

assistant_entry = tk.Entry(window, width=35)

assistant_entry.pack(pady=5)

# User Name

tk.Label(
    window,
    text="What is your name?"
).pack()

user_entry = tk.Entry(window, width=35)

user_entry.pack(pady=5)

# Auto Start

auto_var = tk.IntVar(value=1)

tk.Checkbutton(
    window,
    text="Start automatically when Windows starts",
    variable=auto_var
).pack(pady=15)

# Button

tk.Button(
    window,
    text="Finish Setup",
    width=20,
    command=save_config
).pack(pady=20)

window.mainloop()