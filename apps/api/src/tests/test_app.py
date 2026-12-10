"""Tests for FastAPI app factory, correlation IDs, error envelope, logging, and settings."""

from __future__ import annotations

import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError
from shipproof_api.core.config import ApiSettings
from shipproof_api.core.logging import redact_sensitive_fields
from shipproof_api.main import create_app


def test_correlation_id_validation_and_generation() -> None:
    client = TestClient(create_app())

    valid = client.get("/api/v1/health", headers={"X-Correlation-ID": "req-123_abc.1"})
    assert valid.headers["X-Correlation-ID"] == "req-123_abc.1"

    invalid = client.get("/api/v1/health", headers={"X-Correlation-ID": "bad\nheader value!"})
    assert invalid.headers["X-Correlation-ID"] != "bad\nheader value!"
    assert len(invalid.headers["X-Correlation-ID"]) == 36

    oversized = client.get("/api/v1/health", headers={"X-Correlation-ID": "a" * 100})
    assert len(oversized.headers["X-Correlation-ID"]) == 36


def test_http_404_returns_standard_error_envelope() -> None:
    client = TestClient(create_app())
    res = client.get("/api/v1/nonexistent")
    assert res.status_code == 404
    body = res.json()
    assert set(body.keys()) == {"error"}
    assert body["error"]["code"] == "HTTP_404"
    assert body["error"]["correlation_id"] == res.headers["X-Correlation-ID"]


def test_unhandled_exception_omits_stack_trace() -> None:
    app = create_app()

    def boom() -> None:
        raise RuntimeError("SECRET_DB_PASSWORD_LEAK")

    app.add_api_route("/api/v1/boom", boom, methods=["GET"])

    client = TestClient(app, raise_server_exceptions=False)
    res = client.get("/api/v1/boom")
    assert res.status_code == 500
    body = res.json()
    assert body["error"]["code"] == "INTERNAL_ERROR"
    assert "SECRET_DB_PASSWORD_LEAK" not in res.text
    assert "Traceback" not in res.text


def test_structlog_secret_redaction() -> None:
    event = {"event": "test", "api_key": "12345", "password": "pw", "safe": "ok"}
    redacted = redact_sensitive_fields(None, "info", event)
    assert redacted["api_key"] == "[REDACTED]"
    assert redacted["password"] == "[REDACTED]"
    assert redacted["safe"] == "ok"


def test_settings_validation_rejects_invalid_port() -> None:
    with pytest.raises(ValidationError):
        ApiSettings(api_port=0)


def test_openapi_schema_available() -> None:
    client = TestClient(create_app())
    res = client.get("/openapi.json")
    assert res.status_code == 200
    schema = res.json()
    assert "/api/v1/health" in schema["paths"]
