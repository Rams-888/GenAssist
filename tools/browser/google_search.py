import urllib.parse
import webbrowser

from tools.base_tool import BaseTool


class GoogleSearchTool(BaseTool):

    def __init__(self):

        super().__init__(
            name="google_search",
            description="Search Google."
        )

    def execute(self, query):

        url = "https://www.google.com/search?q=" + urllib.parse.quote(query)

        webbrowser.open(url)

        return {
            "success": True,
            "message": "Google search opened.",
            "data": query
        }