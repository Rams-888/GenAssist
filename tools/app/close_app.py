import subprocess

from tools.base_tool import BaseTool


class CloseApplicationTool(BaseTool):

    def __init__(self):
        super().__init__(
            name="close_application",
            description="Closes a desktop application."
        )

    def execute(self, process):

        try:

            subprocess.run(
                ["taskkill", "/F", "/IM", process],
                capture_output=True,
                text=True
            )

            return {
                "success": True,
                "message": f"{process} closed successfully.",
                "data": None
            }

        except Exception as e:

            return {
                "success": False,
                "message": str(e),
                "data": None
            }