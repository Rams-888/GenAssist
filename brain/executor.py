from automation.tool_dispatcher import ToolDispatcher


class Executor:

    def __init__(self):

        self.dispatcher = ToolDispatcher()

    def execute(self, plan):

        results = []

        for step in plan:

            result = self.dispatcher.dispatch(step)

            results.append(result)

        return results