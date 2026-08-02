import os
import subprocess


class Launcher:

    def launch(self, path):

        if not path:
            return {
                "success": False,
                "message": "Resource not found.",
                "data": None
            }

        try:

            extension = os.path.splitext(path)[1].lower()

            if extension == ".exe":

                subprocess.Popen(path)

            else:

                os.startfile(path)

            return {
                "success": True,
                "message": "Resource launched successfully.",
                "data": path
            }

        except Exception as e:

            return {
                "success": False,
                "message": str(e),
                "data": None
            }