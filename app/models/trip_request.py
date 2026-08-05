from typing import List, Optional

from pydantic import BaseModel, Field


class TripRequest(BaseModel):
    """
    Represents a user's trip planning request.
    """

    source: str = Field(..., description="Source city name")

    destination: str = Field(..., description="Destination city name")

    optimization: str = Field(default="distance", description="distance | cost | time")

    departure_date: Optional[str] = None

    passengers: int = Field(default=1, ge=1)

    preferred_transport: Optional[List[str]] = None

    max_budget: Optional[float] = None
