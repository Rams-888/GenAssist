import tkinter as tk
from tkinter import ttk, messagebox

from config.settings_manager import SettingsManager


class SettingsWindow:

    def __init__(self):

        self.settings = SettingsManager()

        # -----------------------------
        # Create Window FIRST
        # -----------------------------

        self.window = tk.Tk()

        self.window.title("⚙ GenAssist Settings")
        self.window.geometry("700x500")
        self.window.resizable(False, False)

        # -----------------------------
        # Load Settings
        # -----------------------------

        startup = self.settings.get("startup")

        self.name_var = tk.StringVar(
            master=self.window,
            value=self.settings.get("assistant_name")
        )

        self.mode_var = tk.StringVar(
            master=self.window,
            value=self.settings.get("mode")
        )

        self.timeout_var = tk.IntVar(
            master=self.window,
            value=self.settings.get("conversation_timeout")
        )

        self.auto_start_var = tk.BooleanVar(
            master=self.window,
            value=startup["auto_start"]
        )

        self.minimized_var = tk.BooleanVar(
            master=self.window,
            value=startup["start_minimized"]
        )

        self.voice_var = tk.BooleanVar(
            master=self.window,
            value=startup["voice_activation"]
        )

        self.widget_var = tk.BooleanVar(
            master=self.window,
            value=startup["floating_widget"]
        )

        self.create_ui()

        self.window.mainloop()

    # =====================================================

    def create_ui(self):

        notebook = ttk.Notebook(self.window)
        notebook.pack(fill="both", expand=True, padx=10, pady=10)

        self.general_tab = ttk.Frame(notebook)
        self.startup_tab = ttk.Frame(notebook)
        self.voice_tab = ttk.Frame(notebook)
        self.automation_tab = ttk.Frame(notebook)
        self.about_tab = ttk.Frame(notebook)

        notebook.add(self.general_tab, text="General")
        notebook.add(self.startup_tab, text="Startup")
        notebook.add(self.voice_tab, text="Voice")
        notebook.add(self.automation_tab, text="Automation")
        notebook.add(self.about_tab, text="About")

        self.create_general_tab()
        self.create_startup_tab()
        self.create_voice_tab()
        self.create_automation_tab()
        self.create_about_tab()

        # -----------------------------
        # Bottom Buttons
        # -----------------------------

        button_frame = ttk.Frame(self.window)
        button_frame.pack(fill="x", padx=15, pady=10)

        ttk.Button(
            button_frame,
            text="Cancel",
            command=self.window.destroy
        ).pack(side="right", padx=5)

        ttk.Button(
            button_frame,
            text="Save",
            command=self.save_settings
        ).pack(side="right")

    # =====================================================

    def create_general_tab(self):

        ttk.Label(
            self.general_tab,
            text="Assistant Name"
        ).pack(anchor="w", padx=20, pady=(20, 5))

        ttk.Entry(
            self.general_tab,
            textvariable=self.name_var,
            width=35
        ).pack(anchor="w", padx=20)

        ttk.Label(
            self.general_tab,
            text="Assistant Mode"
        ).pack(anchor="w", padx=20, pady=(20, 5))

        ttk.Combobox(
            self.general_tab,
            textvariable=self.mode_var,
            values=[
                "WAKE",
                "CONVERSATION",
                "ASSISTANT"
            ],
            state="readonly",
            width=32
        ).pack(anchor="w", padx=20)

        ttk.Label(
            self.general_tab,
            text="Conversation Timeout (Seconds)"
        ).pack(anchor="w", padx=20, pady=(20, 5))

        ttk.Spinbox(
            self.general_tab,
            from_=5,
            to=300,
            textvariable=self.timeout_var,
            width=10
        ).pack(anchor="w", padx=20)

    # =====================================================

    def create_startup_tab(self):

        ttk.Checkbutton(
            self.startup_tab,
            text="Start GenAssist with Windows",
            variable=self.auto_start_var
        ).pack(anchor="w", padx=20, pady=20)

        ttk.Checkbutton(
            self.startup_tab,
            text="Start Minimized",
            variable=self.minimized_var
        ).pack(anchor="w", padx=20)

        ttk.Checkbutton(
            self.startup_tab,
            text="Enable Voice Activation",
            variable=self.voice_var
        ).pack(anchor="w", padx=20)

        ttk.Checkbutton(
            self.startup_tab,
            text="Enable Floating Widget",
            variable=self.widget_var
        ).pack(anchor="w", padx=20)

    # =====================================================

    def create_voice_tab(self):

        ttk.Label(
            self.voice_tab,
            text="Voice Speed"
        ).pack(anchor="w", padx=20, pady=(20, 5))

        ttk.Scale(
            self.voice_tab,
            from_=50,
            to=200,
            orient="horizontal",
            length=250
        ).pack(anchor="w", padx=20)

    # =====================================================

    def create_automation_tab(self):

        ttk.Label(
            self.automation_tab,
            text="Automation Level"
        ).pack(anchor="w", padx=20, pady=20)

        self.automation_level = tk.StringVar(
            master=self.window,
            value="CONFIRM"
        )

        ttk.Radiobutton(
            self.automation_tab,
            text="Suggest",
            value="SUGGEST",
            variable=self.automation_level
        ).pack(anchor="w", padx=20)

        ttk.Radiobutton(
            self.automation_tab,
            text="Confirm",
            value="CONFIRM",
            variable=self.automation_level
        ).pack(anchor="w", padx=20)

        ttk.Radiobutton(
            self.automation_tab,
            text="Automatic",
            value="AUTO",
            variable=self.automation_level
        ).pack(anchor="w", padx=20)

    # =====================================================

    def create_about_tab(self):

        ttk.Label(
            self.about_tab,
            text="GenAssist",
            font=("Segoe UI", 18, "bold")
        ).pack(pady=20)

        ttk.Label(
            self.about_tab,
            text="Developer : Ramya Sri"
        ).pack()

        ttk.Label(
            self.about_tab,
            text="Version : Developer Preview 1"
        ).pack()

        ttk.Label(
            self.about_tab,
            text="Desktop AI Assistant"
        ).pack(pady=5)

        ttk.Label(
            self.about_tab,
            text="Powered by Python"
        ).pack()

    # =====================================================

    def save_settings(self):

        self.settings.set(
            "assistant_name",
            self.name_var.get()
        )

        self.settings.set(
            "mode",
            self.mode_var.get()
        )

        self.settings.set(
            "conversation_timeout",
            self.timeout_var.get()
        )

        startup = self.settings.get("startup")

        startup["auto_start"] = self.auto_start_var.get()
        startup["start_minimized"] = self.minimized_var.get()
        startup["voice_activation"] = self.voice_var.get()
        startup["floating_widget"] = self.widget_var.get()

        self.settings.set(
            "startup",
            startup
        )

        assistant_name = self.settings.get("assistant_name")

        messagebox.showinfo(
        "GenAssist",
        f"{assistant_name}: Your settings have been saved successfully.\n\nSome changes will take effect after restarting GenAssist."
      )
        self.window.destroy()