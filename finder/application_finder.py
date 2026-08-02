import os
from pathlib import Path


class ApplicationFinder:

    def __init__(self):

        self.search_locations = [
            os.path.join(os.environ["ProgramData"],
                         r"Microsoft\Windows\Start Menu\Programs"),

            os.path.join(os.environ["APPDATA"],
                         r"Microsoft\Windows\Start Menu\Programs"),

            str(Path.home() / "Desktop"),

            r"C:\Program Files",

            r"C:\Program Files (x86)"
        ]

    def find(self, app_name):

        app_name = app_name.lower().replace(".exe", "")

        # Try PATH first
        for folder in os.environ["PATH"].split(";"):

            exe = os.path.join(folder, app_name + ".exe")

            if os.path.exists(exe):
                return exe

        # Search common folders
        for location in self.search_locations:

            if not os.path.exists(location):
                continue

            for root, dirs, files in os.walk(location):

                for file in files:

                    filename = file.lower()

                    if filename.endswith(".exe") or filename.endswith(".lnk"):

                        if app_name in filename:

                            return os.path.join(root, file)

        return None