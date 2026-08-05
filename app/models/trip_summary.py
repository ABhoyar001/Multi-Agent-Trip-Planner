from pydantic import BaseModel, Field


class TripSummary(BaseModel):
    """
    Summary statistics of a planned trip.
    """

    optimization: str = Field(..., description="Optimization strategy used")

    total_distance_km: float = Field(default=0, ge=0)

    total_duration_minutes: int = Field(default=0, ge=0)

    total_cost: float = Field(default=0, ge=0)

    total_legs: int = Field(default=0, ge=0)
