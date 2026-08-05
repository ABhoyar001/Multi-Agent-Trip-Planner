from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.exception_handlers import generic_exception_handler
from app.api.middleware import log_requests

from app.api.routers.health import router as health_router
from app.api.routers.cities import router as city_router
from app.api.routers.routes import router as routes_router
from app.api.routers.transport import router as transport_router
from app.api.routers.planner import router as planner_router

from app.core.config import settings
from app.core.logger import logger


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Runs when the application starts and stops.
    """

    logger.info("========================================")
    logger.info("Starting AI Travel Planner API...")
    logger.info("========================================")

    yield

    logger.info("========================================")
    logger.info("Stopping AI Travel Planner API...")
    logger.info("========================================")


app = FastAPI(
    title=settings.APP_NAME,
    description=settings.DESCRIPTION,
    version=settings.VERSION,
    lifespan=lifespan,
)

# ------------------------------------------------------------------
# CORS Configuration
# ------------------------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change this in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ------------------------------------------------------------------
# Request Logging Middleware
# ------------------------------------------------------------------

app.middleware("http")(log_requests)

# ------------------------------------------------------------------
# Global Exception Handler
# ------------------------------------------------------------------

app.add_exception_handler(
    Exception,
    generic_exception_handler,
)

# ------------------------------------------------------------------
# Routers
# ------------------------------------------------------------------

app.include_router(health_router)
app.include_router(city_router)
app.include_router(routes_router)
app.include_router(transport_router)
app.include_router(planner_router)


@app.get("/")
def root():
    """
    Root endpoint.
    """

    return {
        "message": "Welcome to AI Travel Planner API",
        "version": settings.VERSION,
        "docs": "/docs",
    }
