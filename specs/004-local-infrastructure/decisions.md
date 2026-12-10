# SPEC-004: Architecture & Tooling Decisions

| ID | Decision | Rationale | Status |
| :--- | :--- | :--- | :--- |
| `DEC-004-01` | Use `compose.yaml` at repository root | Canonical Docker Compose v2/v5 filename; avoids legacy `docker-compose.yml` ambiguity. | Adopted |
| `DEC-004-02` | Pin `postgres:17-alpine`, `valkey/valkey:8-alpine`, `chrislusf/seaweedfs:4.57` | Avoids floating `:latest` tags; complies with `BSD-3-Clause` (Valkey) and `Apache-2.0` (SeaweedFS) license policy (excluding `AGPLv3` MinIO). | Adopted |
| `DEC-004-03` | Bind all host ports strictly to `127.0.0.1` | Prevents LAN/public exposure of local dev databases, cache, and object storage. | Adopted |
| `DEC-004-04` | Keep `boto3` and `psycopg` out of `apps/api` in `SPEC-004` | Preserves `SPEC-006` (DB/SQLAlchemy/psycopg) and `SPEC-010` (S3/boto3) scope boundaries; smoke tests use container CLIs + Python stdlib SigV4. | Adopted |
| `DEC-004-05` | Preserve `Python 3.13.15` & `ESLint 9.39.5` local exceptions | Do not silently upgrade dependencies outside `SPEC-004` scope; document Linux container results alongside existing exceptions. | Adopted |
