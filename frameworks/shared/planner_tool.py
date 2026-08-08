from typing import Any

from app.planners.planner_service import PlannerService
from frameworks.shared.base_tool import BaseTool


class PlannerTool(BaseTool):
    """
    Shared Planner Tool.
    """

    @property
    def name(self) -> str:
        return "planner_tool"

    @property
    def description(self) -> str:
        return (
            "Plans a journey between two cities using "
            "distance, cost or time optimization."
        )

    def __init__(self):

        self.planner = PlannerService()

    def execute(
        self,
        source: str,
        destination: str,
        optimization: str = "distance",
    ) -> Any:

        return self.planner.plan_trip(
            source_city=source,
            destination_city=destination,
            optimization=optimization,
        )
