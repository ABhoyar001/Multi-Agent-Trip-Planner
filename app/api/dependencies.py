from functools import lru_cache

from app.services.city_service import CityService
from app.services.edge_service import EdgeService
from app.services.transport_schedule_service import (
    TransportScheduleService,
)
from app.planners.planner_service import PlannerService


@lru_cache
def get_city_service():
    return CityService()


@lru_cache
def get_edge_service():
    return EdgeService()


@lru_cache
def get_transport_schedule_service():
    return TransportScheduleService()


@lru_cache
def get_planner_service():
    return PlannerService()
