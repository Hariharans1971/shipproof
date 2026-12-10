# SPEC-004: Implementation Plan

1. **Docker Compose & Storage Auth Config:**
   - Root [`compose.yaml`](../../compose.yaml) defining `postgres` (`postgres:17-alpine`), `valkey` (`valkey/valkey:8-alpine`), and `seaweedfs` (`chrislusf/seaweedfs:4.57`), attached to `shipproof-internal` bridge network, with named volumes (`shipproof_pgdata`, `shipproof_valkeydata`, `shipproof_seaweeddata`) and `127.0.0.1` loopback port bindings.
   - [`infra/seaweedfs/s3config.json`](../../infra/seaweedfs/s3config.json): local-only non-production credentials matching `.env.example` so `compose up` works out of the box without secret-pattern hits.
2. **Environment & Root Scripts:**
   - Update `.env.example` with `POSTGRES_*`, `DATABASE_URL`, `VALKEY_*`, `S3_*` variables.
   - Add convenience `infra:*` scripts to root `package.json` (`infra:up`, `infra:down`, `infra:ps`, `infra:logs`, `infra:smoke`).
3. **Smoke-Test & Linux Reproducibility Verification:**
   - [`scripts/verify_infra_smoke.py`](../../scripts/verify_infra_smoke.py): Connects to Postgres (`psycopg`/socket/docker exec or `uv` script — since `psycopg` isn't in `apps/api` yet, we can use `docker compose exec` or Python stdlib + `urllib`/AWS SigV4 or `docker run` / `psql` + `valkey-cli` + AWS SigV4 HTTP requests! Wait: Python stdlib `hmac`+`hashlib` can sign AWS SigV4 requests OR we can test S3 via `urllib` + SigV4 without adding premature `boto3`/`psycopg` to `apps/api`!).
   - [`scripts/verify_linux_repro.sh`](../../scripts/verify_linux_repro.sh): Runs inside `node:24-slim` and `ghcr.io/astral-sh/uv:python3.13-bookworm-slim` against a read-only/copied repo workspace to verify `pnpm install --frozen-lockfile --strict-peer-dependencies`, `@esbuild/linux-x64`, Vitest, `next build`, `uv sync --locked`, wheel isolation, and FastAPI `/api/v1/health`.
