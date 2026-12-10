"""Tests for the foundation health domain."""

from __future__ import annotations

from fastapi.testclient import TestClient
from shipproof_api.main import create_app


def test_health_endpoint_returns_foundation_state_only() -> None:
    client = TestClient(create_app())
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    data = response.json()
    assert data == {
        "status": "ok",
        "service": "shipproof-api",
        "version": "0.1.0",
        "environment": "development",
    }
    for forbidden_key in ("database", "redis", "valkey", "s3", "celery", "auth"):
        assert forbidden_key not in data
    assert "X-Correlation-ID" in response.headers
