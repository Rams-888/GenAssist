import tkinter as tk


class SplashScreen:

    def __init__(self):

        self.window = tk.Tk()

        self.window.title("GenAssist")

        self.window.geometry("500x300")

        self.window.resizable(False, False)

        self.window.overrideredirect(True)

        self.center_window()

        self.build()

    # -------------------------------------

    def center_window(self):

        width = 500
        height = 300

        screen_width = self.window.winfo_screenwidth()
        screen_height = self.window.winfo_screenheight()

        x = int((screen_width / 2) - (width / 2))
        y = int((screen_height / 2) - (height / 2))

        self.window.geometry(f"{width}x{height}+{x}+{y}")

    # -------------------------------------

    def build(self):

        frame = tk.Frame(self.window)

        frame.pack(expand=True)

        tk.Label(
            frame,
            text="🤖",
            font=("Segoe UI Emoji", 42)
        ).pack(pady=(15, 5))

        tk.Label(
            frame,
            text="GenAssist",
            font=("Segoe UI", 24, "bold")
        ).pack()

        tk.Label(
            frame,
            text="Desktop AI Assistant",
            font=("Segoe UI", 11)
        ).pack(pady=5)

        self.status = tk.Label(
            frame,
            text="Initializing...",
            font=("Segoe UI", 10)
        )

        self.status.pack(pady=15)

        self.progress = tk.Canvas(
            frame,
            width=250,
            height=18,
            highlightthickness=0
        )

        self.progress.pack()

        self.bar = self.progress.create_rectangle(
            0,
            0,
            0,
            18,
            fill="#4CAF50",
            outline=""
        )

    # -------------------------------------

    def update_progress(self, percent):

        width = int(250 * percent / 100)

        self.progress.coords(
            self.bar,
            0,
            0,
            width,
            18
        )

        self.window.update()

    def update_status(self, text):

      self.status.config(text=text)

      self.window.update()
    # -------------------------------------

    def close(self):

        self.window.destroy()