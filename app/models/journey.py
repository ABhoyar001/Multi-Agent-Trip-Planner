from typing import List

from pydantic import BaseModel

from app.models.journey_leg import JourneyLeg
from app.models.trip_summary import TripSummary


class Journey(BaseModel):
    """
    Complete journey returned by the planner.
    """

    summary: TripSummary

    legs: List[JourneyLeg]
