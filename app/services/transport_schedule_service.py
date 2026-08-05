from typing import List, Optional

from app.models.transport_schedule import TransportSchedule
from app.services.base_service import BaseService


class TransportScheduleService(BaseService):
    """
    Service responsible for managing
    transport schedules.
    """

    def __init__(self):
        super().__init__("transport_schedules.json")

        self.schedules: List[TransportSchedule] = [
            TransportSchedule(**schedule) for schedule in self.data
        ]

    def get_all_schedules(self) -> List[TransportSchedule]:
        """
        Returns all schedules.
        """
        return self.schedules

    def get_schedules_by_route(self, route_id: str) -> List[TransportSchedule]:
        """
        Returns schedules for a route.
        """

        return [
            schedule for schedule in self.schedules if schedule.route_id == route_id
        ]

    def get_schedules_by_transport(
        self, transport_mode: str
    ) -> List[TransportSchedule]:
        """
        Returns schedules for a transport mode.
        """

        return [
            schedule
            for schedule in self.schedules
            if schedule.transport_mode.lower() == transport_mode.lower()
        ]

    def get_cheapest_schedule(self, route_id: str) -> Optional[TransportSchedule]:
        """
        Returns the cheapest schedule
        for a route.
        """

        schedules = self.get_schedules_by_route(route_id)

        if not schedules:
            return None

        return min(schedules, key=lambda schedule: schedule.fare)

    def get_fastest_schedule(self, route_id: str) -> Optional[TransportSchedule]:
        """
        Returns the fastest schedule
        for a route.
        """

        schedules = self.get_schedules_by_route(route_id)

        if not schedules:
            return None

        return min(schedules, key=lambda schedule: schedule.duration_minutes)
