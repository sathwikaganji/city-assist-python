from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    r = client.get("/health")
    assert r.status_code == 200

def test_personalize():
    payload = {
        "profile":{"age":65,"medical_flags":["asthma"]},
        "context":{"aqi":180,"zone":"Central"}
    }
    r = client.post("/v1/alerts/personalize", json=payload)
    assert r.status_code == 200
    assert "because" in r.json()
