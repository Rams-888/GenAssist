from tools.tool_manager import ToolManager
from tools.register_tools import register_all_tools


class ToolDispatcher:

    def __init__(self):

        self.manager = ToolManager()

        register_all_tools(self.manager)

    def dispatch(self, data):

        intent = data.get("intent", "").upper()

        parameters = data.get("parameters", {})

        # -------------------------
        # OPEN APPLICATION
        # -------------------------

        if intent == "OPEN_APPLICATION":

            app = parameters.get("app")

            if app:

                return self.manager.execute(
                    "open_application",
                    app=app
                )

        # -------------------------
        # CLOSE APPLICATION
        # -------------------------

        elif intent == "CLOSE_APPLICATION":

            process = parameters.get("process")

            if process:

                return self.manager.execute(
                    "close_application",
                    process=process
                )
                # -------------------------
        # SEARCH GOOGLE
        # -------------------------

        elif intent == "SEARCH_GOOGLE":

            query = parameters.get("query")

            if query:

                return self.manager.execute(
                    "google_search",
                    query=query
                )

        # -------------------------
        # SEARCH YOUTUBE
        # -------------------------

        elif intent == "SEARCH_YOUTUBE":

            query = parameters.get("query")

            if query:

                return self.manager.execute(
                    "youtube_search",
                    query=query
                )

        # -------------------------
        # OPEN WEBSITE
        # -------------------------

        elif intent == "OPEN_WEBSITE":

            url = parameters.get("url")

            if url:

                return self.manager.execute(
                    "open_website",
                    url=url
                )
                # -------------------------
        # VISION
        # -------------------------

        elif intent == "VISION_QUESTION":

            question = parameters.get("question")

            if question:

                return self.manager.execute(
                    "vision",
                    question=question
                )
        return {
            "success": False,
            "message": "Intent not supported.",
            "data": None
        }
    