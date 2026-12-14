import pytest
from app import app, votes


@pytest.fixture
def client():
    votes["cats"] = 0
    votes["dogs"] = 0
    app.config["TESTING"] = True
    return app.test_client()


def test_home_page_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Cats vs Dogs" in response.data


def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"


def test_vote_for_cats(client):
    client.post("/vote/cats")
    assert client.get("/api/votes").get_json()["cats"] == 1


def test_vote_for_dogs(client):
    client.post("/vote/dogs")
    client.post("/vote/dogs")
    assert client.get("/api/votes").get_json()["dogs"] == 2


def test_invalid_choice_returns_404(client):
    assert client.post("/vote/birds").status_code == 404
