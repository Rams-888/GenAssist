from finder.resource_finder import ResourceFinder
from finder.launcher import Launcher

from tools.base_tool import BaseTool


class OpenApplicationTool(BaseTool):

    def __init__(self):

        super().__init__(
            name="open_application",
            description="Opens applications dynamically."
        )

        self.finder = ResourceFinder()

        self.launcher = Launcher()

    def execute(self, app):

        path = self.finder.find(app)

        if path is None:

            return {
                "success": False,
                "message": f"Unable to find '{app}'.",
                "data": None
            }

        return self.launcher.launch(path)