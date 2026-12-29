from fastapi.testclient import TestClient
import httpx
from pydantic import Field

from rentease.main import app
from decimal import Decimal

from rentease.services import exchange


client = TestClient(app)


def test_create_property() -> None:
    payload = {
        "title": "Sunny Flat",
        "address": "12 Lake Road",
        "monthly_rent": "15000.00",
        "bedrooms": 2,
    }

    response = client.post("/properties", json=payload)
    assert response.status_code == 201
    assert response.json()["title"] == "Sunny Flat"
    assert response.json()["is_available"] is True
    assert response.json()["monthly_rent"] == "15000.00"
    assert response.json()["bedrooms"] == 2


def test_get_property() -> None:
    payload = {
        "title": "Green Villa",
        "address": "45 Park Street",
        "monthly_rent": "20000.00",
        "bedrooms": 3,
    }

    created = client.post("/properties", json=payload)
    property_id = created.json()["id"]

    response = client.get(f"/properties/{property_id}")

    # status code, and title
    assert response.status_code == 200
    assert response.json()["title"] == "Green Villa"


def test_get_missing_property() -> None:
    response = client.get("/properties/99999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Property not found"

def test_delete_property() -> None:
    payload = {
        "title": "Cozy Cottage",
        "address": "78 Hill Lane",
        "monthly_rent": "12000.00",
        "bedrooms": 1,
    }

    created = client.post("/properties", json=payload)
    property_id = created.json()["id"]

    response = client.delete(f"/properties/{property_id}")

    assert response.status_code == 204

    # Verify that the property is no longer available
    get_response = client.get(f"/properties/{property_id}")
    assert get_response.status_code == 404
    
    
    
from decimal import Decimal

from rentease.services import exchange


def test_rent_conversions(monkeypatch) -> None:
    async def fake_rate(client, base, quote) -> Decimal:
        return Decimal("0.01")

    monkeypatch.setattr(exchange, "fetch_rate", fake_rate)
    payload = {
        "title": "Test Flat",
        "address": "1 Test Road",
        "monthly_rent": "10000.00",
        "bedrooms": 1,
    }
    property_id = client.post("/properties", json=payload).json()["id"]

    response = client.get(f"/properties/{property_id}/rent-conversions")

    assert response.status_code == 200
    assert response.json() == {"USD": "100.00", "EUR": "100.00"}    
    


def test_fail_rent_conversion(monkeypatch) -> None:
    async def fake_rate_fail(client , base , quote) -> Decimal:
        raise httpx.ConnectError("down")
    
    monkeypatch.setattr(exchange, "fetch_rate", fake_rate_fail)
    payload = {
        "title": "Test Flat",
        "address": "1 Test Road",
        "monthly_rent": "10000.00",
        "bedrooms": 1,
    } 
    
    property_id = client.post("/properties", json=payload).json()["id"]
    response = client.get(f"/properties/{property_id}/rent-conversions")
    
    assert response.status_code == 502
    
     