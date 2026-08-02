import time

from assistant.controller import AssistantController
from ui.splash import SplashScreen


class Bootstrap:

    def __init__(self):

        self.controller = None

    def initialize(self):

        splash = SplashScreen()

        # -------------------------
        # Loading Settings
        # -------------------------

        splash.update_status("Loading Settings...")

        splash.update_progress(20)

        time.sleep(0.4)

        # -------------------------
        # Initializing Modules
        # -------------------------

        splash.update_status("Initializing Modules...")

        splash.update_progress(50)

        time.sleep(0.4)

        # -------------------------
        # Creating Assistant
        # -------------------------

        splash.update_status("Creating Assistant...")

        self.controller = AssistantController()

        splash.update_progress(80)

        time.sleep(0.4)

        # -------------------------
        # Finalizing
        # -------------------------

        splash.update_status("Starting GenAssist...")

        splash.update_progress(100)

        time.sleep(0.5)

        splash.close()

    def start(self):

        self.initialize()

        self.controller.run()