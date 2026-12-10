"""FastAPI application factory for ShipProof foundation."""

from __future__ import annotations

from collections.abc import AsyncIterator, Awaitable, Callable
from contextlib import asynccontextmanager

import structlog
from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from shipproof_api.core.config import ApiSettings
from shipproof_api.core.errors import (
    CORRELATION_ID_HEADER,
    register_exception_handlers,
    resolve_correlation_id,
)
from shipproof_api.core.logging import configure_logging
from shipproof_api.domains.health.router import router as health_router


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    """Emit structured startup and shutdown lifecycle logs."""
    logger = structlog.get_logger("shipproof_api")
    settings: ApiSettings = app.state.settings
    logger.info("api.startup", service=settings.service_name, environment=settings.app_env)
    try:
        yield
    finally:
        logger.info("api.shutdown", service=settings.service_name)


def create_app(settings: ApiSettings | None = None) -> FastAPI:
    """Create and configure the ShipProof FastAPI application."""
    configure_logging()
    cfg = settings or ApiSettings()

    app = FastAPI(
        title="ShipProof API",
        version=cfg.version,
        lifespan=lifespan,
    )
    app.state.settings = cfg

    app.add_middleware(
        CORSMiddleware,
        allow_origins=cfg.cors_origins,
        allow_credentials=False,
        allow_methods=["GET", "OPTIONS"],
        allow_headers=["Content-Type", CORRELATION_ID_HEADER],
        expose_headers=[CORRELATION_ID_HEADER],
    )

    @app.middleware("http")
    async def correlation_middleware(
        request: Request,
        call_next: Callable[[Request], Awaitable[Response]],
    ) -> Response:
        cid = resolve_correlation_id(request.headers.get(CORRELATION_ID_HEADER))
        request.state.correlation_id = cid
        structlog.contextvars.clear_contextvars()
        structlog.contextvars.bind_contextvars(correlation_id=cid)
        response = await call_next(request)
        response.headers[CORRELATION_ID_HEADER] = cid
        return response

    register_exception_handlers(app)
    app.include_router(health_router, prefix="/api/v1")
    return app


app = create_app()
