from app.algorithms.planner_engine import PlannerEngine
from app.planners.journey_builder import JourneyBuilder
from app.services.city_service import CityService


class PlannerService:
    """
    Main service responsible for planning a trip.
    This is the ONLY class the outside world should use.
    """

    def __init__(self):

        self.city_service = CityService()

        self.planner = PlannerEngine()

        self.builder = JourneyBuilder()

    def plan_trip(
        self,
        source_city: str,
        destination_city: str,
        optimization: str = "distance",
    ):

        source = self.city_service.get_city_by_name(source_city)

        if source is None:
            raise ValueError(f"Unknown city: {source_city}")

        destination = self.city_service.get_city_by_name(destination_city)

        if destination is None:
            raise ValueError(f"Unknown city: {destination_city}")

        planner_result = self.planner.plan(
            source.city_id,
            destination.city_id,
            optimization,
        )

        return self.builder.build(planner_result)
