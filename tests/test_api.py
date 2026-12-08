
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base, get_db
from app.main import app


# Create an isolated, in-memory SQLite database for tests.
TEST_DATABASE_URL = "sqlite://"

test_engine = create_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)

TestingSessionLocal = sessionmaker(
    bind=test_engine,
    autoflush=False,
    autocommit=False,
)


@pytest.fixture
def client():
    # Create fresh tables for each test.
    Base.metadata.create_all(bind=test_engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    # Do not use a TestClient context manager:
    # that would trigger the application's production startup routine.
    test_client = TestClient(app)
    yield test_client

    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=test_engine)


def test_root_endpoint(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "service": "sample-task-api",
        "status": "ok",
    }


def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy",
        "database": "reachable",
    }


def test_create_and_list_users(client):
    response = client.post(
        "/users",
        json={
            "email": "test@example.com",
            "name": "Test User",
        },
    )

    assert response.status_code == 201
    assert response.json()["email"] == "test@example.com"

    response = client.get("/users")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == "Test User"


def test_create_and_list_tasks(client):
    user_response = client.post(
        "/users",
        json={
            "email": "taskuser@example.com",
            "name": "Task User",
        },
    )

    user_id = user_response.json()["id"]

    response = client.post(
        f"/users/{user_id}/tasks",
        json={"title": "Learn CI/CD"},
    )

    assert response.status_code == 201
    assert response.json()["title"] == "Learn CI/CD"

    response = client.get(f"/users/{user_id}/tasks")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["done"] is False
