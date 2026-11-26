from fastapi.testclient import TestClient
from dashboard.dashboard_server import app

def test_api_stats_auth(monkeypatch):
    # Set a required token
    monkeypatch.setenv("JOBDECK_TOKEN", "super_secret_token_123")
    client = TestClient(app)
    
    # 1. Access without token should fail
    resp = client.get("/api/stats")
    assert resp.status_code == 401, f"Expected 401, got {resp.status_code}"
    
    # 2. Access with token should succeed
    resp_auth = client.get("/api/stats", headers={"Authorization": "Bearer super_secret_token_123"})
    assert resp_auth.status_code == 200, f"Expected 200, got {resp_auth.status_code}"

