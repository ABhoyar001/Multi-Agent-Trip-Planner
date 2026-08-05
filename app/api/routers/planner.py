from fastapi import APIRouter, Depends

from app.api.dependencies import get_planner_service
from app.api.tags import Tags
from app.models.api_response import APIResponse
from app.models.trip_request import TripRequest
from app.planners.planner_service import PlannerService

router = APIRouter(
    prefix="/api/v1/planner",
    tags=[Tags.PLANNER],
)


@router.post("/plan-trip", response_model=APIResponse)
def plan_trip(
    request: TripRequest,
    planner_service: PlannerService = Depends(get_planner_service),
):
    """
    Plans a trip between two cities.
    """

    journey = planner_service.plan_trip(
        source_city=request.source,
        destination_city=request.destination,
        optimization=request.optimization,
    )

    return APIResponse(
        success=True,
        message="Journey planned successfully.",
        data=journey,
    )
