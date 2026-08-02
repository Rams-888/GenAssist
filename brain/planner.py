class Planner:

    def create_plan(self, data):

        intent = data.get("intent")

        parameters = data.get("parameters", {})

        return [
            {
                "intent": intent,
                "parameters": parameters
            }
        ]