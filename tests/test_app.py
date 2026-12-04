from app.app import app

client = app.test_client()

def test_home():
    r = client.get("/")
    assert r.status_code == 200
    assert r.get_json()["version"] == "1.0"

def test_health():
    assert client.get("/health").get_json() == {"status": "ok"}

def test_metrics():
    client.get("/")
    assert b"app_requests_total" in client.get("/metrics").data
