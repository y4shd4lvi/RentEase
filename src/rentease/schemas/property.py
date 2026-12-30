from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class PropertyCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    address: str = Field(min_length=5, max_length=255)
    monthly_rent: Decimal = Field(gt=0, max_digits=10, decimal_places=2)
    bedrooms: int = Field(ge=0, le=20)


class PropertyResponse(PropertyCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
    is_available: bool
    
    
class PropertyUpdate(BaseModel):
    title: str = Field(default=None, min_length=3, max_length=100)
    address: str = Field(default=None, min_length=5, max_length=255)
    monthly_rent: Decimal = Field(default=None, gt=0, max_digits=10, decimal_places=2)
    bedrooms: int = Field(default=None, ge=0, le=20)
    
       
        
