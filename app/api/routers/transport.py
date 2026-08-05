from fastapi import APIRouter, Depends
from app.api.dependencies import get_transport_schedule_service
from app.api.tags import Tags
from app.services.transport_schedule_service import (
    TransportScheduleService,
)
from app.models.api_response import APIResponse


router = APIRouter(
    prefix="/api/v1/transport-schedules",
    tags=[Tags.TRANSPORT],
)


@router.get("/")
def get_all_transport_schedules(
    schedule_service: TransportScheduleService = Depends(
        get_transport_schedule_service
    ),
):
    """
    Returns all transport schedules.
    """
    # return schedule_service.get_all_schedules()
    return APIResponse(
        success=True,
        message="Schedules fetched successfully.",
        data=schedule_service.get_all_schedules(),
    )
