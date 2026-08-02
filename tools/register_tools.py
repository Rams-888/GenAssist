from tools.app.open_app import OpenApplicationTool
from tools.app.close_app import CloseApplicationTool
from tools.browser.open_website import OpenWebsiteTool
from tools.browser.google_search import GoogleSearchTool
from tools.browser.youtube_search import YouTubeSearchTool
from tools.input.mouse_tool import MouseTool
from tools.input.keyboard_tool import KeyboardTool
from tools.vision.vision_tool import VisionTool


def register_all_tools(tool_manager):

    tool_manager.register_tool(OpenApplicationTool())

    tool_manager.register_tool(CloseApplicationTool())
    tool_manager.register_tool(OpenWebsiteTool())
    tool_manager.register_tool(GoogleSearchTool())
    tool_manager.register_tool(YouTubeSearchTool())
    tool_manager.register_tool(MouseTool())
    tool_manager.register_tool(KeyboardTool())
    tool_manager.register_tool(VisionTool())