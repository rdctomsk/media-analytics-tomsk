from asyncio import run
from collections.abc import AsyncIterator
from unittest.mock import AsyncMock

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.redis import check_redis_connection
from app.db.session import get_db_session
from app.main import app
from app.workers.tasks import ping


async def _fake_session() -> AsyncIterator[AsyncSession]:
    yield AsyncMock(spec=AsyncSession)


@pytest.fixture
def client(monkeypatch: pytest.MonkeyPatch) -> TestClient:
    monkeypatch.setattr("app.main._database_is_healthy", AsyncMock(return_value=True))
    monkeypatch.setattr("app.main._redis_is_healthy", AsyncMock(return_value=True))
    app.dependency_overrides[get_db_session] = _fake_session
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


def test_database_health(client: TestClient) -> None:
    response = client.get("/health/db")
    assert response.status_code == 200
    assert response.json()["data"]["status"] == "healthy"


def test_redis_connection(monkeypatch: pytest.MonkeyPatch) -> None:
    ping_mock = AsyncMock(return_value=True)
    monkeypatch.setattr("app.core.redis.redis_client.ping", ping_mock)
    assert run(check_redis_connection()) is True
    ping_mock.assert_awaited_once()


def test_health_api(client: TestClient) -> None:
    for path in ("/health", "/health/db", "/health/redis", "/health/all"):
        response = client.get(path)
        assert response.status_code == 200
        assert response.json()["success"] is True


def test_celery_ping_task(caplog: pytest.LogCaptureFixture) -> None:
    with caplog.at_level("INFO"):
        result = ping.run()
    assert result == "Celery ping task completed"
    assert result in caplog.text


def test_openapi_has_documented_health_routes(client: TestClient) -> None:
    schema = client.get("/openapi.json").json()
    for path in ("/health", "/health/db", "/health/redis", "/health/all"):
        operation = schema["paths"][path]["get"]
        assert operation["summary"]
        assert operation["description"]
        assert operation["responses"]["200"]
