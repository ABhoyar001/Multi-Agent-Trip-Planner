from pydantic import BaseModel


class TransportSchedule(BaseModel):
    """
    Transport schedule.
    """

    schedule_id: str

    route_id: str

    transport_mode: str

    operator: str

    departure_time: str

    arrival_time: str

    duration_minutes: int

    fare: float

    frequency: str
