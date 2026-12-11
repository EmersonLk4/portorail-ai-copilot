import os

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine

from app.db.session import check_database, get_engine
from app.main import app


@pytest.fixture
def client():
    yield TestClient(app)
    app.dependency_overrides.clear()


def test_ready_when_database_answers(client):
    app.dependency_overrides[get_engine] = lambda: create_engine("sqlite://")

    response = client.get("/health/ready")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "ok"}


def test_not_ready_when_database_is_down(client):
    # Porta 1: nada a escutar; a ligação falha logo.
    unreachable = create_engine(
        "postgresql+psycopg://user:pass@127.0.0.1:1/db", connect_args={"connect_timeout": 2}
    )
    app.dependency_overrides[get_engine] = lambda: unreachable

    response = client.get("/health/ready")

    assert response.status_code == 503
    assert response.json() == {"status": "error", "database": "unavailable"}
    # A resposta nunca expõe a ligação nem a palavra-passe.
    assert "pass" not in response.text


@pytest.mark.postgres
@pytest.mark.skipif(not os.environ.get("DATABASE_URL"), reason="sem DATABASE_URL")
def test_real_postgres_is_reachable():
    get_engine.cache_clear()
    try:
        assert check_database(get_engine())
    finally:
        get_engine.cache_clear()
