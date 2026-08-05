from pydantic import BaseModel


class Edge(BaseModel):
    """
    Represents a connection between two cities.
    """

    route_id: str

    source: str

    destination: str

    distance_km: float

    available_transport: list[str]
