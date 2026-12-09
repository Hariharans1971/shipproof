# Dependency & License Audit (`AUD-009`)

- **Verified Versions:** `GitHub Spec Kit v1.4.9` (local CLI), `FastAPI 0.166.0` (`0.165.2` PyPI), `SQLAlchemy 2.1.9` (`2.0.58`), `Alembic 1.20.1`, `OpenTelemetry API 1.46.1`, `Next.js 16.5`/`16.5.1` (`16.4.6` npm), `React 19.3.1`, `Vitest 5.1.2`, `@xyflow/react 13.0.3`.
- **Compatibility Status:** All `21` dependencies in `version-compatibility.md` are **Researched Compatibility** (`Not Yet Tested` experimentally until `SPEC-003`–`005` lockfile/CI validation). Exact pinning deferred to `SPEC-003`.
- **License Compliance:** `MIT`/`Apache-2.0`/`BSD-3-Clause`/`PostgreSQL` core; `psycopg` (`LGPL-3.0-only`) and `axe-core` (`MPL-2.0`) unmodified external deps only; `OWASP ASVS v5.0.0` (`CC BY-SA 4.0`) with attribution; `MinIO` (`AGPLv3`, archived), `Garage` (`AGPLv3`), `Redis 7.4+` (`RSALv2/SSPLv1/AGPLv3`), and `calcom/cal.com` (`AGPL-3.0`) excluded/reference-only.
