from app.algorithms.generic_dijkstra import GenericDijkstra
from app.algorithms.weight_calculator import WeightCalculator


class PlannerEngine:
    """
    Central planner responsible for selecting
    the appropriate optimization.
    """

    def __init__(self):

        self.dijkstra = GenericDijkstra()

    def plan(
        self,
        source: str,
        destination: str,
        optimization: str = "distance",
    ):

        strategies = {
            "distance": WeightCalculator.distance,
            "cost": WeightCalculator.cost,
            "time": WeightCalculator.time,
        }

        weight_function = strategies.get(optimization)

        if weight_function is None:

            raise ValueError(f"Unknown optimization: {optimization}")

        result = self.dijkstra.find_route(
            source,
            destination,
            weight_function,
            optimization,
        )

        if result is None:
            return None

        # Keep backward compatibility with JourneyBuilder
        if optimization == "distance":
            result["total_distance"] = result["total_weight"]
        elif optimization == "cost":
            result["total_cost"] = result["total_weight"]
        elif optimization == "time":
            result["total_duration"] = result["total_weight"]

        return result
