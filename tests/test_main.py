from fastapi.testclient import TestClient

from rentease.core.config import get_settings
from rentease.main import app

client = TestClient(app)


def test_health_check() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_app_info() -> None: 
    response = client.get("/app-info")
    
    settings = get_settings()
    
    assert response.status_code == 200
    assert response.json() == {
    "name": settings.app_name,
    "version": settings.app_version,
}
    
    
    
    
     
      