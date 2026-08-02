from automation.tool_dispatcher import ToolDispatcher


class Executor:

    def __init__(self):

        self.dispatcher = ToolDispatcher()

    def execute(self, plan):

        results = []

        for step in plan:

            result = self.dispatcher.dispatch(step)

            results.append(result)

        # ----------------------------
        # Single Step Plan
        # ----------------------------

        if len(results) == 1:

            return results[0]

        # ----------------------------
        # Multi Step Plan
        # ----------------------------

        return {
            "success": True,
            "message": "Plan executed successfully.",
            "data": results
        }