import pytest
from app import create_app


@pytest.fixture
def client(tmp_path):
    app = create_app(str(tmp_path / "test.db"))
    app.config["TESTING"] = True
    return app.test_client()


def test_homepage(client):
    response = client.get("/")
    assert response.status_code == 200


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_version(client):
    response = client.get("/version")
    assert response.status_code == 200
    assert response.json["version"] == "1.0.0"


def test_submit_leave(client):
    response = client.post("/leave", data={
        "employee": "Test Employee",
        "reason": "Vacation",
        "days": 3
    })
    assert response.status_code == 302

    response = client.get("/")
    assert b"Test Employee" in response.data


def test_invalid_leave(client):
    response = client.post("/leave", data={
        "employee": "Test Employee",
        "reason": "Vacation",
        "days": -5
    })
    assert response.status_code == 400                                                                                                                                                                        