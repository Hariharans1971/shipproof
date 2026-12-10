"""Pydantic schemas for the foundation health domain."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    """Foundation-only health payload (no fake DB/S3/queue readiness)."""

    status: Literal["ok"] = "ok"
    service: str = Field(min_length=1)
    version: str = Field(min_length=1)
    environment: str = Field(min_length=1)
