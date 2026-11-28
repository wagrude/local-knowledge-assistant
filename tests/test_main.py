from fastapi.testclient import TestClient
import pytest
from app.main import create_app


@pytest.fixture(scope="function")
def test_client():
    with TestClient(create_app()) as client:
        yield client


def test_health(test_client):
    response = test_client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
