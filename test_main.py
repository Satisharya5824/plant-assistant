from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health():
    assert client.get("/health").status_code == 200

def test_short_question():
    response = client.post("/ask", json={"question": "hi"})
    assert response.status_code == 422