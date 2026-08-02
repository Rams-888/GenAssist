import urllib.parse
import webbrowser

from tools.base_tool import BaseTool


class YouTubeSearchTool(BaseTool):

    def __init__(self):

        super().__init__(
            name="youtube_search",
            description="Search YouTube."
        )

    def execute(self, query):

        url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote(query)

        webbrowser.open(url)

        return {
            "success": True,
            "message": "YouTube search opened.",
            "data": query
        }