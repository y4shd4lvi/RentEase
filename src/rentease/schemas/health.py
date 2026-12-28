from pydantic import BaseModel


class HealthResponse(BaseModel):
    status: str


class AppInfoResponse(BaseModel):
    name: str
    version: str
