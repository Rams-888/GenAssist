from abc import ABC, abstractmethod


class BaseTool(ABC):
    """
    Base class for every tool in GenAssist.
    """

    def __init__(self, name: str, description: str):
        self.name = name
        self.description = description

    @abstractmethod
    def execute(self, **kwargs):
        """
        Execute the tool.

        Returns:
            dict:
            {
                "success": bool,
                "message": str,
                "data": any
            }
        """
        pass

    def info(self):
        return {
            "name": self.name,
            "description": self.description
        }