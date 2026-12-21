import os

os.environ["SAFEPAY_LLM"] = "0"
os.environ["SAFEPAY_DB"] = "sqlite://"
from fastapi.testclient import TestClient

from .main import app
from .preprocess import clean

client = TestClient(app, headers={"x-safepay": "1"})


def test_validation():
    for s in ["   ", "123", "x" * 2001]:
        r = client.post("/api/analyse", json={"text": s})
        assert r.status_code == 422 and s not in r.text
    assert "123" not in clean("K123, https://example.invalid/123 user123@example.org")


def test_risk():
    for s, risk in [
        ("Send your PIN now", "High risk"),
        ("xyzq", "Insufficient information"),
        ("How are you doing this morning?", "Low apparent risk"),
    ]:
        assert client.post("/api/analyse", json={"text": s}).json()["risk"] == risk
    assert not client.get("/api/history").json()


def test_private_summary():
    uid = client.post(
        "/api/analyse", json={"text": "share your PIN 815277", "save": True}
    ).json()["id"]
    path = "/api/history/" + uid
    other = TestClient(app, headers={"x-safepay": "1"})
    assert not other.get("/api/history").json()
    assert other.patch(path, json={"feedback": "Incorrect"}).status_code == 404
    assert client.patch(path, json={"feedback": "Helpful"}).is_success
    r = client.get("/api/history")
    assert "815277" not in r.text and r.json()[0]["feedback"] == "Helpful"
    client.delete(path)
    assert not client.get("/api/history").json()
