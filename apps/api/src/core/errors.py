"""Standard error envelope and correlation ID utilities."""

from __future__ import annotations

import re
import uuid
from typing import Any

from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from starlette.exceptions import HTTPException as StarletteHTTPException

CORRELATION_ID_HEADER = "X-Correlation-ID"
_CORRELATION_RE = re.compile(r"^[A-Za-z0-9._-]{1,64}$")


class ErrorDetail(BaseModel):
    field: str | None = None
    message: str = Field(min_length=1)
    type: str | None = None


class ErrorBody(BaseModel):
    code: str = Field(min_length=1)
    message: str = Field(min_length=1)
    correlation_id: str = Field(min_length=1)
    details: list[ErrorDetail] = Field(default_factory=list)


class ErrorEnvelope(BaseModel):
    error: ErrorBody


def resolve_correlation_id(raw_value: str | None) -> str:
    """Validate incoming correlation ID or generate a fresh UUIDv4."""
    if raw_value is not None:
        candidate = raw_value.strip()
        if _CORRELATION_RE.fullmatch(candidate):
            return candidate
    return str(uuid.uuid4())


def _get_correlation_id(request: Request) -> str:
    cid = getattr(request.state, "correlation_id", None)
    return cid if isinstance(cid, str) and cid else str(uuid.uuid4())


def _envelope_response(
    status_code: int,
    code: str,
    message: str,
    correlation_id: str,
    details: list[ErrorDetail] | None = None,
) -> JSONResponse:
    payload = ErrorEnvelope(
        error=ErrorBody(
            code=code,
            message=message,
            correlation_id=correlation_id,
            details=details or [],
        )
    )
    return JSONResponse(
        status_code=status_code,
        content=payload.model_dump(),
        headers={CORRELATION_ID_HEADER: correlation_id},
    )


async def http_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    http_exc = (
        exc if isinstance(exc, StarletteHTTPException) else StarletteHTTPException(status_code=500)
    )
    cid = _get_correlation_id(request)
    msg = str(http_exc.detail) if http_exc.detail else "HTTP error"
    return _envelope_response(http_exc.status_code, f"HTTP_{http_exc.status_code}", msg, cid)


async def validation_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    cid = _get_correlation_id(request)
    details: list[ErrorDetail] = []
    if isinstance(exc, RequestValidationError):
        for err in exc.errors():
            loc = ".".join(str(part) for part in err.get("loc", ()))
            details.append(
                ErrorDetail(
                    field=loc or None,
                    message=str(err.get("msg", "Invalid value")),
                    type=str(err.get("type", "validation_error")),
                )
            )
    return _envelope_response(422, "VALIDATION_ERROR", "Request validation failed", cid, details)


async def unhandled_exception_handler(request: Request, _exc: Exception) -> JSONResponse:
    cid = _get_correlation_id(request)
    return _envelope_response(500, "INTERNAL_ERROR", "An unexpected error occurred", cid)


def register_exception_handlers(app: Any) -> None:
    """Attach standard ErrorEnvelope handlers to the FastAPI application."""
    app.add_exception_handler(StarletteHTTPException, http_exception_handler)
    app.add_exception_handler(RequestValidationError, validation_exception_handler)
    app.add_exception_handler(Exception, unhandled_exception_handler)
