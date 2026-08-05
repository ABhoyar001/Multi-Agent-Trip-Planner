from typing import Optional

from pydantic import BaseModel

from app.models.journey import Journey


class PlannerResponse(BaseModel):
    """
    Represents the response returned
    by the journey planner.
    """

    success: bool

    message: str

    journey: Optional[Journey] = None

    execution_time_ms: float
