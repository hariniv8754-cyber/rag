import pytest

from fastapi.testclient import TestClient

from main import app


@pytest.fixture
def client(monkeypatch):

    monkeypatch.setenv(
        "OPENAI_API_KEY",
        "test-api-key"
    )

    with TestClient(app) as test_client:
        yield test_client


def test_health(client):

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_prediction(client):

    response = client.post(
        "/predict",
        json={
            "hours_studied": 5,
            "attendance_percentage": 85,
            "assignments_completed": 10
        }
    )

    assert response.status_code == 200
    assert "predicted_marks" in response.json()


def test_chat(client, monkeypatch):

    monkeypatch.setattr(
        app.state.llm,
        "generate_answer",
        lambda question, documents: "Students need 75 percent attendance."
    )

    response = client.post(
        "/chat",
        json={
            "session_id": "test-session",
            "message": "What is the minimum attendance?"
        }
    )

    assert response.status_code == 200
    assert "75 percent" in response.json()["answer"]
    assert "attendance.txt" in response.json()["sources"]


def test_history(client):

    response = client.get(
        "/history",
        params={"session_id": "test-session"}
    )

    assert response.status_code == 200

    history = response.json()["history"]

    assert len(history) >= 2


def test_invalid_prediction(client):

    response = client.post(
        "/predict",
        json={
            "hours_studied": 30,
            "attendance_percentage": 85,
            "assignments_completed": 10
        }
    )

    assert response.status_code == 422