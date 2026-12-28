from fastapi import FastAPI

from rentease.core.config import get_settings
from rentease.schemas.health import AppInfoResponse, HealthResponse

settings = get_settings()
app = FastAPI(title=settings.app_name, version=settings.app_version)


@app.get("/health", response_model=HealthResponse)
def health_check() -> HealthResponse:
    return HealthResponse(status="ok")


@app.get("/app-info", response_model=AppInfoResponse)
def app_info() -> AppInfoResponse:
    return AppInfoResponse(name=settings.app_name, version=settings.app_version)
