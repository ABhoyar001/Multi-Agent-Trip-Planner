from typing import Optional

from pydantic import BaseModel

from app.models.user_preference import UserPreference


class PlannerRequest(BaseModel):
    """
    Represents a route planning request.
    """

    source: str

    destination: str

    preference: UserPreference

    departure_date: Optional[str] = None

    departure_time: Optional[str] = None
