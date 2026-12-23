import sys
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "app")
)

from app import app


def test_health():

    client = app.test_client()

    response = client.get("/health")

    assert response.status_code == 200


def test_facilities():

    client = app.test_client()

    response = client.get("/api/facilities")

    data = response.get_json()

    assert len(data) == 3

    assert data[0]["name"] == "Coimbatore Solar Park"


def test_total_generation():

    client = app.test_client()

    response = client.get("/api/facilities")

    data = response.get_json()

    total = sum(farm["generation"] for farm in data)

    assert total == 690


def test_failure_detection(monkeypatch):

    monkeypatch.setenv("SIMULATE_FAILURE", "true")

    client = app.test_client()

    response = client.get("/health")

    assert response.status_code == 503
    assert response.get_json()["status"] == "unhealthy"