from fastapi import APIRouter, Depends
from app.api.dependencies import get_edge_service
from app.api.tags import Tags
from app.services.edge_service import EdgeService
from app.models.api_response import APIResponse


router = APIRouter(
    prefix="/api/v1/routes",
    tags=[Tags.ROUTES],
)


@router.get("/")
def get_all_routes(
    edge_service: EdgeService = Depends(get_edge_service),
):
    """
    Returns all available routes.
    """
    # return edge_service.get_all_edges()
    return APIResponse(
        success=True,
        message="Routes fetched successfully.",
        data=edge_service.get_all_edges(),
    )
