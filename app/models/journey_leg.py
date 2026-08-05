from pydantic import BaseModel, Field
from typing import Optional


class JourneyLeg(BaseModel):
    """
    Represents one leg of a journey.
    """

    source: str = Field(..., description="Source city")

    destination: str = Field(..., description="Destination city")

    transport: str = Field(..., description="Transport mode")

    operator: Optional[str] = Field(default=None, description="Transport operator")

    distance_km: float = Field(..., ge=0, description="Distance in kilometers")

    fare: Optional[float] = Field(default=None, ge=0, description="Fare")

    duration_minutes: Optional[int] = Field(
        default=None, ge=0, description="Travel duration"
    )
