from brain.planner import Planner
from brain.executor import Executor


class Brain:

    def __init__(self):

        self.planner = Planner()

        self.executor = Executor()

    def think(self, data):

        plan = self.planner.create_plan(data)

        results = self.executor.execute(plan)

        return results