import customtkinter as ctk

# -----------------------------
# Appearance
# -----------------------------

from ui.theme import apply_theme

apply_theme()


class WelcomeWindow(ctk.CTk):

    def __init__(self, assistant_name, user_name, greeting):

        super().__init__()

        self.result = None

        self.title("GenAssist")

        self.geometry("520x420")

        self.resizable(False, False)

        # Center Window
        self.update_idletasks()

        width = 520
        height = 420

        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()

        x = (screen_width // 2) - (width // 2)
        y = (screen_height // 2) - (height // 2)

        self.geometry(f"{width}x{height}+{x}+{y}")

        # Title

        title = ctk.CTkLabel(
            self,
            text="🤖 " + assistant_name,
            font=("Segoe UI", 28, "bold")
        )

        title.pack(pady=(30,10))

        # Greeting

        greet = ctk.CTkLabel(
            self,
            text=f"{greeting}, {user_name}!",
            font=("Segoe UI", 22)
        )

        greet.pack()

        # Message

        msg = ctk.CTkLabel(
            self,
            text="Ready whenever you need me.",
            font=("Segoe UI", 16)
        )

        msg.pack(pady=20)

        # Start Button

        start_btn = ctk.CTkButton(
            self,
            text="🟢 Start Assistant",
            width=250,
            height=45,
            command=self.start
        )

        start_btn.pack(pady=10)

        # Sleep Button

        sleep_btn = ctk.CTkButton(
            self,
            text="🌙 Sleep",
            width=250,
            height=45,
            fg_color="#444444",
            hover_color="#555555",
            command=self.sleep
        )

        sleep_btn.pack(pady=10)

        # Settings Button

        settings_btn = ctk.CTkButton(
            self,
            text="⚙ Settings",
            width=250,
            height=45,
            fg_color="#222222",
            hover_color="#333333",
            command=self.settings
        )

        settings_btn.pack(pady=10)

    def start(self):

        self.result = "START"

        self.destroy()

    def sleep(self):

        self.result = "SLEEP"

        self.destroy()

    def settings(self):

        self.result = "SETTINGS"

        self.destroy()


def show_welcome(assistant_name, user_name, greeting):

    app = WelcomeWindow(
        assistant_name,
        user_name,
        greeting
    )

    app.mainloop()

    return app.result