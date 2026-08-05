from fastapi import APIRouter

from app.api.tags import Tags

router = APIRouter(
    prefix="/api/v1/health",
    tags=[Tags.HEALTH],
)


@router.get("/")
def health():
    """
    Health check endpoint.
    """

    return {
        "status": "healthy",
        "service": "AI Travel Planner API",
        "version": "1.0.0",
    }
