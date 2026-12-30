from decimal import Decimal

import httpx
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from rentease.db.session import get_db
from rentease.models.property import Property
from rentease.schemas.property import PropertyCreate, PropertyResponse, PropertyUpdate
from rentease.services import exchange

router = APIRouter(prefix="/properties", tags=["Properties"])


def get_property_or_404(property_id: int, db: Session = Depends(get_db)) -> Property:
    found = db.get(Property, property_id)
    if found is None:
        raise HTTPException(status_code=404, detail="Property not found")
    return found


def save(db: Session, item: Property, changes: dict) -> Property:
    for field, value in changes.items():
        setattr(item, field, value)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@router.post("", response_model=PropertyResponse, status_code=status.HTTP_201_CREATED)
def create_property(data: PropertyCreate, db: Session = Depends(get_db)):
    return save(db, Property(), data.model_dump())


@router.get("", response_model=list[PropertyResponse])
def list_properties(db: Session = Depends(get_db)):
    return db.scalars(select(Property).order_by(Property.id)).all()


@router.get("/{property_id}", response_model=PropertyResponse)
def get_property(item: Property = Depends(get_property_or_404)):
    return item


@router.put("/{property_id}", response_model=PropertyResponse)
def replace_property(
    data: PropertyCreate,
    item: Property = Depends(get_property_or_404),
    db: Session = Depends(get_db),
):
    return save(db, item, data.model_dump())


@router.patch("/{property_id}", response_model=PropertyResponse)
def update_property(
    data: PropertyUpdate,
    item: Property = Depends(get_property_or_404),
    db: Session = Depends(get_db),
):
    return save(db, item, data.model_dump(exclude_unset=True))


@router.delete("/{property_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_property(
    item: Property = Depends(get_property_or_404),
    db: Session = Depends(get_db),
) -> None:
    db.delete(item)
    db.commit()


@router.get("/{property_id}/rent-conversions")
async def rent_conversions(
    item: Property = Depends(get_property_or_404),
) -> dict[str, Decimal]:
    try:
        return await exchange.convert_amount(item.monthly_rent)
    except httpx.HTTPError:
        raise HTTPException(status_code=502, detail="Exchange rate service failed")