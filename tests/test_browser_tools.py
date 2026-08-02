from tools.tool_manager import ToolManager
from tools.register_tools import register_all_tools


manager = ToolManager()

register_all_tools(manager)

manager.execute(
    "google_search",
    query="GenAssist AI Agent"
)

manager.execute(
    "youtube_search",
    query="Python Tutorial"
)