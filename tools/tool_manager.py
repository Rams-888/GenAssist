from tools.register import ToolRegistry


class ToolManager:

    def __init__(self):

        self.registry = ToolRegistry()

    def register_tool(self, tool):

        self.registry.register(tool)

    def execute(self, tool_name, **kwargs):

        tool = self.registry.get(tool_name)

        if tool is None:

            return {
                "success": False,
                "message": f"Tool '{tool_name}' not found.",
                "data": None
            }

        return tool.execute(**kwargs)