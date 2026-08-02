import webbrowser

from tools.base_tool import BaseTool


class OpenWebsiteTool(BaseTool):

    def __init__(self):

        super().__init__(
            name="open_website",
            description="Opens a website."
        )

    def execute(self, url):

        try:

            webbrowser.open(url)

            return {
                "success": True,
                "message": "Website opened.",
                "data": url
            }

        except Exception as e:

            return {
                "success": False,
                "message": str(e),
                "data": None
            }