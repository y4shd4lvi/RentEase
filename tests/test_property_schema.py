import pytest
from pydantic import ValidationError
from decimal import Decimal

from rentease.schemas.property import PropertyCreate


def test_valid_property():
    property_data = PropertyCreate(
        title="2BHK Apartment",
        address="Kothrud, Pune",
        monthly_rent=Decimal("18000.00"),
        bedrooms=2,
    )
    assert property_data.title == "2BHK Apartment"
    assert property_data.monthly_rent == Decimal("18000.00")
    assert property_data.bedrooms == 2
    assert property_data.address == "Kothrud, Pune"
 

def test_negative_rent_rejected():
    with pytest.raises(ValidationError):
        PropertyCreate(
            title="2BHK Apartment",
            address="Kothrud, Pune",
            monthly_rent=Decimal("-18000.00"),
            bedrooms=2,
        )
    