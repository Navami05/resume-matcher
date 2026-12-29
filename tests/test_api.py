from fastapi.testclient import TestClient

from matcher.api import app

client = TestClient(app)


def test_score_endpoint():
    response = client.post(
        "/score",
        files={"resume": ("resume.txt", b"Python developer")},
        data={"job": "Python and Docker"},
    )
    assert response.status_code == 200
    assert response.json()["missing"] == ["docker"]


def test_home_page():
    assert client.get("/").status_code == 200

