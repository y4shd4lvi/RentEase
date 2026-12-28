from decimal import Decimal

from pydantic import BaseModel, Field


class PropertyCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    address: str = Field(min_length=5, max_length=255)
    monthly_rent: Decimal = Field(gt=0, max_digits=10, decimal_places=2)
    bedrooms: int = Field(ge=0, le=20)


class PropertyResponse(PropertyCreate):
    id: int
    is_available: bool
