from tools.base_tool import BaseTool
from vision.vision_manager import VisionManager


class VisionTool(BaseTool):

    def __init__(self):

        super().__init__(
            name="vision",
            description="Analyze the current screen."
        )

        self.vision = VisionManager()

    def execute(self, question):

        try:

            answer = self.vision.ask(question)

            return {
                "success": True,
                "message": answer,
                "data": answer
            }

        except Exception as e:

            return {
                "success": False,
                "message": str(e),
                "data": None
            }