"""Structured JSON logging with sensitive-field redaction."""

from __future__ import annotations

from collections.abc import MutableMapping
from typing import Any

import structlog

_REDACTED_KEYS = frozenset({"password", "secret", "token", "api_key", "authorization", "cookie"})


def redact_sensitive_fields(
    _logger: Any,
    _method_name: str,
    event_dict: MutableMapping[str, Any],
) -> MutableMapping[str, Any]:
    """Redact sensitive keys from structured log events."""
    for key in list(event_dict.keys()):
        lowered = key.lower()
        if any(s in lowered for s in _REDACTED_KEYS):
            event_dict[key] = "[REDACTED]"
    return event_dict


def configure_logging() -> None:
    """Configure structlog JSON output with secret redaction."""
    structlog.configure(
        processors=[
            structlog.contextvars.merge_contextvars,
            structlog.processors.add_log_level,
            structlog.processors.TimeStamper(fmt="iso"),
            redact_sensitive_fields,
            structlog.processors.JSONRenderer(),
        ],
        logger_factory=structlog.PrintLoggerFactory(),
        cache_logger_on_first_use=True,
    )
