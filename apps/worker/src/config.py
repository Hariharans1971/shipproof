"""Validated settings for the ShipProof worker foundation."""

from __future__ import annotations

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class WorkerSettings(BaseSettings):
    """Configuration for the broker-free SPEC-003 worker foundation."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_ignore_empty=False,
        str_strip_whitespace=True,
        extra="ignore",
    )

    app_env: str = Field(default="development", min_length=1)
    service_name: str = Field(default="shipproof-worker", min_length=1)
    version: str = Field(default="0.1.0", min_length=1)
