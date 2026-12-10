"""Health router for ShipProof API foundation."""

from __future__ import annotations

from fastapi import APIRouter, Request
from shipproof_api.core.config import ApiSettings
from shipproof_api.core.errors import ErrorEnvelope
from shipproof_api.domains.health.schemas import HealthResponse

router = APIRouter(tags=["health"])


@router.get(
    "/health",
    response_model=HealthResponse,
    responses={500: {"model": ErrorEnvelope}},
    summary="Foundation health check",
)
async def get_health(request: Request) -> HealthResponse:
    """Return actual foundation service status only."""
    settings: ApiSettings = request.app.state.settings
    return HealthResponse(
        status="ok",
        service=settings.service_name,
        version=settings.version,
        environment=settings.app_env,
    )
