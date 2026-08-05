# City Service
from typing import List, Optional

from app.models.city import City
from app.services.base_service import BaseService


class CityService(BaseService):
    """
    Service responsible for managing city data.
    """

    def __init__(self):

        super().__init__("cities.json")

        self.cities: List[City] = [City(**city) for city in self.data]

    def get_all_cities(self) -> List[City]:

        return self.cities

    def get_city_by_name(self, name: str) -> Optional[City]:

        for city in self.cities:

            if city.name.lower() == name.lower():

                return city

        return None

    def get_city_by_id(self, city_id: str) -> Optional[City]:

        for city in self.cities:

            if city.city_id == city_id:

                return city

        return None

    def city_exists(self, name: str) -> bool:

        return self.get_city_by_name(name) is not None
