# Backend Foundation (`apps/api`)

- **References:** `SPEC-002` [backend-architecture.md](../../002-system-architecture/architecture/backend-architecture.md), [module-boundaries.md](../../002-system-architecture/architecture/module-boundaries.md), `fastapi-development` skill.

## 1. Canonical Domain Structure

Per `SPEC-002` ratification (`AUD-003`), `apps/api/src/domains/` is the canonical backend domain root:

```text
apps/api/
├── pyproject.toml              # uv workspace member ("shipproof-api")
└── src/
    └── shipproof_api/          # (or src/ with pythonpath = ["src"])
        ├── __init__.py
        ├── main.py             # FastAPI app factory, lifespan, /api/v1 router, CORS
        ├── core/
        │   ├── config.py       # pydantic-settings BaseSettings (validated env)
        │   ├── logging.py      # structlog JSON configuration
        │   └── errors.py       # Standard error envelope (SPEC-002-AR-011)
        ├── adapters/           # Empty/placeholder boundary for SPEC-010/015/020
        ├── domains/            # Canonical 35-module domain root (health/system in SPEC-003)
        │   └── health/
        │       ├── router.py   # GET /api/v1/health
        │       ├── schemas.py  # HealthResponse (Pydantic v2)
        │       └── tests/
        │           └── test_health.py
        └── tests/
            └── test_app.py
```

## 2. Import & Layering Rules

- `router.py` -> `service.py` -> `repository.py` -> `models.py` (no reverse imports).
- Cross-domain direct imports of `repository.py` or `models.py` are forbidden and enforced via `import-linter` (`SPEC-003` contract config / `SPEC-005` CI gate).
- **No live DB/Auth/S3 in `SPEC-003`:** `/api/v1/health` returns service status, version, and environment without requiring PostgreSQL (`SPEC-006`) or Clerk (`SPEC-008`).
