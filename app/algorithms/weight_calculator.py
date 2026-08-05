from app.services.transport_schedule_service import TransportScheduleService


class WeightCalculator:
    """
    Calculates the weight of travelling through an edge
    depending on the optimization strategy.
    """

    schedule_service = TransportScheduleService()

    @staticmethod
    def distance(edge):
        """
        Weight = Distance (km)
        """
        return edge["distance"]

    @classmethod
    def cost(cls, edge):
        """
        Weight = Cheapest fare on the route.
        """

        schedules = cls.schedule_service.get_schedules_by_route(edge["route_id"])

        if not schedules:
            return float("inf")

        return min(schedule.fare for schedule in schedules)

    @classmethod
    def time(cls, edge):
        """
        Weight = Fastest travel duration.
        """

        schedules = cls.schedule_service.get_schedules_by_route(edge["route_id"])

        if not schedules:
            return float("inf")

        return min(schedule.duration_minutes for schedule in schedules)
