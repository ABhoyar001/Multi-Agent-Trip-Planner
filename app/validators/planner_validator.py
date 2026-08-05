from app.exceptions.city_not_found import CityNotFoundException
from app.exceptions.invalid_optimization import (
    InvalidOptimizationException,
)
from app.exceptions.invalid_trip_request import (
    InvalidTripRequestException,
)
from app.services.city_service import CityService


class PlannerValidator:
    """
    Validates trip planning requests before execution.
    """

    VALID_OPTIMIZATIONS = {
        "distance",
        "cost",
        "time",
    }

    def __init__(self):

        self.city_service = CityService()

    def validate(
        self,
        source: str,
        destination: str,
        optimization: str,
    ):

        if source == destination:
            raise InvalidTripRequestException(
                "Source and destination cannot be the same."
            )

        if optimization not in self.VALID_OPTIMIZATIONS:
            raise InvalidOptimizationException(optimization)

        if self.city_service.get_city_by_name(source) is None:
            raise CityNotFoundException(source)

        if self.city_service.get_city_by_name(destination) is None:
            raise CityNotFoundException(destination)
