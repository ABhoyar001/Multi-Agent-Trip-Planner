from pydantic import BaseModel


class City(BaseModel):
    """
    Represents a city.
    """

    city_id: str
    name: str
    state: str
    latitude: float
    longitude: float
