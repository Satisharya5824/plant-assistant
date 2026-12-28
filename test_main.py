from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health():
    assert client.get("/health").status_code == 200

def test_short_question():
    response = client.post("/ask", json={"question": "hi"})
    assert response.status_code == 422

def test_equipment_found():
    response = client.get("/equipment/P101")
    assert response.status_code == 200
    assert response.json()["name"] == "Cooling water pump"

def test_equipment_not_found():
    response = client.get("/equipment/X999")
    assert response.status_code == 404
