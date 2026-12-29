from itertools import count

from fastapi import APIRouter, status, HTTPException
from rentease.schemas.property import (
    PropertyCreate,
    PropertyResponse,
    PropertyUpdate,
)

from decimal import Decimal

import httpx

from rentease.services import exchange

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
    
    
###################################################################################
#FUNCTION TO FIND INDEX OF PROPERTY IN LIST, USED FOR UPDATE AND REPLACE ENDPOINTS    
def find_index(property_id: int) -> int:
    for index, item in enumerate(properties):
        if item.id == property_id:
            return index
    raise HTTPException(status_code=404, detail="Property not found")
###################################################################################




@router.put("/{property_id}", response_model=PropertyResponse)
def replace_property(property_id: int, data: PropertyCreate) -> PropertyResponse:
    index = find_index(property_id)
    updated = PropertyResponse(
        id=property_id,
        is_available=properties[index].is_available,
        **data.model_dump(),
    )
    properties[index] = updated
    return updated


@router.patch("/{property_id}", response_model=PropertyResponse)
def update_property(property_id: int, data: PropertyUpdate) -> PropertyResponse:
    index = find_index(property_id)
    changes = data.model_dump(exclude_unset=True)
    properties[index] = properties[index].model_copy(update=changes)
    return properties[index]  


@router.delete("/{property_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_property(property_id: int) -> None:
    index = find_index(property_id)
    properties.pop(index)
    return None


@router.get("/{property_id}/rent-conversions")
async def rent_conversions(property_id: int) -> dict[str, Decimal]:
    rent = properties[find_index(property_id)].monthly_rent
    try:
        return await exchange.convert_amount(rent)
    except httpx.HTTPError:
        raise HTTPException(status_code=502, detail="Exchange rate service failed")

 
 
