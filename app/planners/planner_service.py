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
        budget: float | None = None,
        preferred_transport: str | None = None,
        travel_date: str | None = None,
    ):

        source = self.city_service.get_city_by_name(source_city)

        if source is None:
            raise ValueError(f"Unknown city: {source_city}")

        destination = self.city_service.get_city_by_name(destination_city)

        if destination is None:
            raise ValueError(f"Unknown city: {destination_city}")

        print("\nPlannerService")
        print("=" * 60)
        print(f"Budget              : {budget}")
        print(f"Preferred Transport : {preferred_transport}")
        print(f"Travel Date         : {travel_date}")
        print("=" * 60)

        planner_result = self.planner.plan(
            source.city_id,
            destination.city_id,
            optimization,
        )

        return self.builder.build(planner_result)
