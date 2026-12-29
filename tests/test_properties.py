from fastapi.testclient import TestClient
from pydantic import Field

from rentease.main import app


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
    
    