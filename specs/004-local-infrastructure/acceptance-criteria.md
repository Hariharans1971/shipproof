# SPEC-004: Acceptance Criteria

| AC ID | Criterion | Verification |
| :--- | :--- | :--- |
| `SPEC-004-AC-001` | `docker compose config` validates `compose.yaml` with `postgres`, `valkey`, and `seaweedfs` and loopback `127.0.0.1` bindings. | `docker compose config` (`exit=0`) |
| `SPEC-004-AC-002` | All 3 containers start and reach `healthy` status. | `docker compose up -d --wait` & `docker compose ps` |
| `SPEC-004-AC-003` | PostgreSQL accepts authenticated connections and persists disposable test data across `docker compose restart postgres`. | `scripts/verify_infra_smoke.py` |
| `SPEC-004-AC-004` | Valkey rejects unauthenticated `PING`, accepts authenticated `SET`/`GET`, and persists data across restart. | `scripts/verify_infra_smoke.py` |
| `SPEC-004-AC-005` | SeaweedFS S3 denies anonymous requests (`403`/`401`), accepts SigV4 authenticated bucket create, object upload, SHA-256 download match, delete, and persists across restart. | `scripts/verify_infra_smoke.py` |
| `SPEC-004-AC-006` | Isolated Linux containers verify `pnpm install --frozen-lockfile --strict-peer-dependencies`, `@esbuild/linux-x64`, Vitest, `next build`, `uv sync --locked`, wheel isolation, and FastAPI `/api/v1/health`. | Linux container run (`exit=0`) |
| `SPEC-004-AC-007` | Existing `SPEC-003` tests, `verify_governance.py`, `verify_spec_001.py`, `verify_spec_002.py`, `verify_spec_003.py`, and `git diff --check` pass (`98` SPEC-002 docs preserved, `0` secrets). | Validator & test suite (`exit=0`) |
