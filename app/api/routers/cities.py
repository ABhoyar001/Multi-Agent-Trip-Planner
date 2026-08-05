from fastapi import APIRouter, Depends
from app.api.dependencies import get_city_service
from app.api.tags import Tags
from app.services.city_service import CityService
from app.models.api_response import APIResponse


router = APIRouter(
    prefix="/api/v1/cities",
    tags=[Tags.CITIES],
)


@router.get("/")
def get_all_cities(
    city_service: CityService = Depends(get_city_service),
):
    """
    Returns all cities.
    """
    # return city_service.get_all_cities()
    return APIResponse(
        success=True,
        message="Cities fetched successfully.",
        data=city_service.get_all_cities(),
    )
