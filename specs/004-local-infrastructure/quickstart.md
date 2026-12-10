# SPEC-004: Local Infrastructure Quickstart

## 1. Environment Setup
Copy `.env.example` to `.env` if not already present:
```powershell
Copy-Item .env.example .env
```

Default loopback host ports (configurable via `.env`):
- **PostgreSQL:** `127.0.0.1:${POSTGRES_PORT:-15432}` -> container `postgres:5432` (avoids host conflict on `5432`)
- **Valkey:** `127.0.0.1:${VALKEY_PORT:-6379}` -> container `valkey:6379`
- **SeaweedFS S3:** `127.0.0.1:${S3_PORT:-8333}` -> container `seaweedfs:8333`

Container-to-container connections inside `shipproof-internal` continue using service names and internal ports (`postgres:5432`, `valkey:6379`, `seaweedfs:8333`).

## 2. Lifecycle Commands (PowerShell 5.1 & Linux)
- **Start infrastructure (wait for healthy):** `docker compose up -d --wait` (or `pnpm run infra:up`)
- **Check service health:** `docker compose ps` (or `pnpm run infra:ps`)
- **View logs:** `docker compose logs -f --tail=100` (or `pnpm run infra:logs`)
- **Run infrastructure smoke tests:** `python scripts/verify_infra_smoke.py` (or `pnpm run infra:smoke`)
- **Stop without deleting data:** `docker compose stop` (or `pnpm run infra:stop`)
- **Stop and remove containers (preserves named volumes):** `docker compose down` (or `pnpm run infra:down`)
- **Restart services:** `docker compose restart`
- **Start application dev servers:** `pnpm run dev`

> **Destructive Volume Reset (Requires Explicit Confirmation):** `docker compose down -v` deletes all local PostgreSQL, Valkey, and SeaweedFS data volumes.
