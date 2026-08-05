from pydantic import BaseModel


class TransportMode(BaseModel):

    mode: str

    average_speed_kmph: float

    comfort: int

    eco_score: int

    cost_factor: int

    availability: str
