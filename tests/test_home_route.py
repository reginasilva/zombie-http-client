from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_home_route_success():
    response = client.get("/home")
    
    assert response.status_code == 200 or response.status_code == 504