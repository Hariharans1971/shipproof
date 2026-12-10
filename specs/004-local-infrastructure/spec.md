# SPEC-004: Local Docker Infrastructure

- **Specification ID:** `SPEC-004`
- **Branch:** `chore/004-local-infrastructure`
- **Base Commit:** `4886b31` (`SPEC-003` merged via PR #7)
- **Target Version:** `v0.1.0` (MVP target `v0.3.0`)
- **Status:** `In Progress`

---

## 1. Objective & Scope

Provision reproducible local Docker Compose infrastructure (`compose.yaml`) for ShipProof development and resolve the deferred `SPEC-003` Linux clean-install verification inside isolated containers.

### In Scope
1. **PostgreSQL** (`postgres:17-alpine`) with persistent named volume, loopback-only host binding (`127.0.0.1`), and `pg_isready` health check.
2. **Valkey** (`valkey/valkey:8-alpine`) with persistent AOF/RDB storage, password authentication (`--requirepass`), loopback-only host binding, and `valkey-cli ping` health check.
3. **SeaweedFS** (`chrislusf/seaweedfs:4.57`) private S3-compatible object storage (`weed mini` with `-s3.config` identity authentication, persistent `/data` volume, loopback-only S3 port `127.0.0.1:8333`, no anonymous public buckets).
4. **Private Docker bridge network** (`shipproof-internal`) isolating service-to-service traffic.
5. **Safe `.env.example`** with local-only placeholder/generated credentials and zero committed `.env` secrets.
6. **Linux Clean-Install Reproducibility** via isolated `node:24-slim` + `ghcr.io/astral-sh/uv:python3.13-bookworm-slim` containers.
7. **Smoke-Test & Developer Commands** compatible with Windows PowerShell `5.1` and Linux.

### Out of Scope (Explicit Exclusions)
- Kubernetes, cloud production deployment, multi-region infra (`SPEC-068`).
- Production database schemas, SQLAlchemy models, Alembic migrations, tenant provisioning (`SPEC-006`, `SPEC-007`).
- Clerk authentication (`SPEC-008`), RBAC (`SPEC-009`), application-level S3 upload/presigned metadata (`SPEC-010`).
- Full Celery orchestration (`SPEC-015`), enterprise monitoring (`SPEC-066`), or standalone GRC/compliance systems.

---

## 2. Functional & Non-Functional Requirements

| ID | Requirement | Verification |
| :--- | :--- | :--- |
| `SPEC-004-FR-001` | Root `compose.yaml` provisions `postgres`, `valkey`, and `seaweedfs` with pinned tags, healthchecks, and `shipproof-internal` network. | `docker compose config` & `docker compose ps` |
| `SPEC-004-FR-002` | All host-exposed ports bind strictly to `127.0.0.1` (loopback only). | `compose.yaml` & `docker compose port` |
| `SPEC-004-FR-003` | PostgreSQL persists synthetic data across container restart (`docker compose restart postgres`). | `scripts/verify_infra_smoke.py` |
| `SPEC-004-FR-004` | Valkey enforces `requirepass` auth, rejects unauthenticated `PING`, and passes authenticated `SET`/`GET` + persistence. | `scripts/verify_infra_smoke.py` |
| `SPEC-004-FR-005` | SeaweedFS S3 enforces `s3config.json` auth, denies anonymous access, and passes authenticated bucket create, upload, SHA-256 download check, delete, and restart persistence. | `scripts/verify_infra_smoke.py` |
| `SPEC-004-FR-006` | `.env.example` documents all local infra variables with safe non-production defaults; `.env` remains git-ignored. | `verify_governance.py` & `git status` |
| `SPEC-004-NFR-001` | Isolated Linux containers verify `pnpm install --frozen-lockfile --strict-peer-dependencies`, `@esbuild/linux-x64`, Vitest, `next build`, `uv sync --locked`, wheel isolation, and FastAPI `/api/v1/health`. | Linux container smoke run |
| `SPEC-004-NFR-002` | All manually maintained files remain `< 1000` lines, zero secrets committed, and all `98` `SPEC-002` docs preserved. | `verify_governance.py` & `verify_spec_002.py` |
