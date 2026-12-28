from itertools import count

from fastapi import APIRouter, status, HTTPException

from rentease.schemas.property import PropertyCreate, PropertyResponse

router = APIRouter(prefix="/properties", tags=["Properties"])

properties: list[PropertyResponse] = []
id_counter = count(1)


@router.post("", response_model=PropertyResponse, status_code=status.HTTP_201_CREATED)
def create_property(data: PropertyCreate) -> PropertyResponse:
    new_property = PropertyResponse(
        id=next(id_counter), is_available=True, **data.model_dump()
    )
    properties.append(new_property)
    return new_property


@router.get("", response_model=list[PropertyResponse])
def list_properties() -> list[PropertyResponse]:
    return properties


@router.get("/{property_id}", response_model=PropertyResponse)
def get_property(property_id: int) -> PropertyResponse:
    for property in properties:
        if property.id == property_id:
            return property
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND, detail="Property not found"
    )
