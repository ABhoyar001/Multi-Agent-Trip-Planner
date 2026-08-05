from app.models.journey import Journey
from app.models.journey_leg import JourneyLeg
from app.models.trip_summary import TripSummary

from app.services.city_service import CityService
from app.services.edge_service import EdgeService
from app.services.transport_schedule_service import (
    TransportScheduleService,
)


class JourneyBuilder:
    """
    Builds a strongly typed Journey object from the planner result.
    """

    def __init__(self):
        self.city_service = CityService()
        self.edge_service = EdgeService()
        self.schedule_service = TransportScheduleService()

    def _select_schedule(self, route_id: str, optimization: str):

        schedules = self.schedule_service.get_schedules_by_route(route_id)

        if not schedules:
            return None

        if optimization == "cost":
            return min(schedules, key=lambda s: s.fare)

        elif optimization == "time":
            return min(schedules, key=lambda s: s.duration_minutes)

        return min(schedules, key=lambda s: s.duration_minutes)

    def build(self, planner_result):

        if planner_result is None:
            return None

        optimization = planner_result["optimization"]
        path = planner_result["path"]

        legs = []

        total_distance = 0
        total_cost = 0
        total_duration = 0

        for i in range(len(path) - 1):

            edge = self.edge_service.find_edge(
                path[i],
                path[i + 1],
            )

            schedule = self._select_schedule(
                edge.route_id,
                optimization,
            )

            source = self.city_service.get_city_by_id(path[i])
            destination = self.city_service.get_city_by_id(path[i + 1])

            fare = schedule.fare if schedule else 0
            duration = schedule.duration_minutes if schedule else 0

            total_distance += edge.distance_km
            total_cost += fare
            total_duration += duration

            legs.append(
                JourneyLeg(
                    source=source.name,
                    destination=destination.name,
                    transport=schedule.transport_mode if schedule else "Unknown",
                    operator=schedule.operator if schedule else None,
                    distance_km=edge.distance_km,
                    fare=fare,
                    duration_minutes=duration,
                )
            )

        summary = TripSummary(
            optimization=optimization,
            total_distance_km=total_distance,
            total_duration_minutes=total_duration,
            total_cost=total_cost,
            total_legs=len(legs),
        )

        return Journey(
            summary=summary,
            legs=legs,
        )
