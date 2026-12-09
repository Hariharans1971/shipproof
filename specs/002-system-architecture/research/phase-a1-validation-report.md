# SPEC-002 Phase A.1: Architecture Validation & Refinement Report

- **Review Date:** `2026-12-09`
- **Branch:** `docs/002-system-architecture` (base `7af7478`)
- **Status:** `Phase A.1 Complete — Ready for Phase B Review`

## 1. Research Claims Inspected, Confirmed & Corrected

| Claim Inspected | Phase A Claim | Phase A.1 Verification Result | Action Taken |
| :--- | :--- | :--- | :--- |
| **SQLAlchemy version** | `2.1.10` (Wikipedia) | **Corrected:** `sqlalchemy.org` / PyPI shows **`2.1.9`** (`2026-11-16`) + `2.0.58`. | Updated `source-register.md` & `version-compatibility.md`. |
| **FastAPI version** | `0.165.2` | **Refined:** PyPI `0.165.2` (`2026-12-05`); GitHub release **`0.166.0`** (`2026-12-08`). | Recorded both exact tags & dates. |
| **Next.js version** | `16.5.0` | **Refined:** `nextjs.org` **`16.5` / `16.5.1`** (`2026-12-02`); npm `16.4.6`. | Recorded exact release & npm tags. |
| **Alembic & OTel** | `1.20.1` / `1.46.x` | **Confirmed:** PyPI `alembic 1.20.1` (`2026-10-21`), `opentelemetry-api 1.46.1` (`2026-12-04`). | Marked `Directly Verified`. |
| **GitHub Spec Kit** | `v1.4.9` | **Confirmed:** Local `specify version` → `1.4.9` (`agy`, Python `3.12.13`). | Marked `Directly Verified`. |
| **React, Vitest, xyflow** | `19.x` / current | **Confirmed:** npm `react 19.3.1` (`2026-10-14`), `vitest 5.1.2` (`2026-11-25`), `@xyflow/react 13.0.3` (`2026-11-17`). | Added exact versions & dates. |
| **CHANGELOG `SPEC-001`** | "not yet merged" | **Corrected:** `SPEC-001` merged into `develop` at `e9936ec` (PR #3). | Fixed `CHANGELOG.md` line 13 preserving `38225a8`. |

## 2. Key Architectural Refinements

- **Object Storage (`ADR-005`):** Primary local **SeaweedFS** (`Apache-2.0`, fallback **RustFS**); primary prod **Cloudflare R2** (fallback **AWS S3**); MinIO excluded (`AGPLv3`, archived).
- **Tenancy (`ADR-002`):** Weighted matrix (`4.15/5.00`) selects **Hybrid (`platform` + `tenant_<id>` default + Enterprise `dedicated_db`)**, explicitly noting schema-per-tenant is not inherently more secure than RLS without `policies.py` and deferring scale limits to `SPEC-006`/`007` benchmarks.
- **AI Gateway (`ADR-004`):** Simplified to **internal `HTTPX` adapters + Pydantic v2** (dropping LiteLLM proxy in MVP), failing closed when no endpoint meets ZDR privacy policy.
- **Worker (`Celery + Valkey`):** Explicitly **at-least-once** + idempotency keys (no false exactly-once promise); Linux Docker required on Windows.
- **Assurance Graph:** PostgreSQL relational graph + recursive CTEs; **tamper-evident** (`SHA-256`, signatures, append-only logs) distinguished from absolute immutability (honoring TTL/deletion/legal hold).

## 3. Planned `scripts/verify_spec_002.py` (To Implement in Phase B / Audit in Phase C)

Future `scripts/verify_spec_002.py` (plus controlled negative fixtures) will validate: (1) all required `specs/002-system-architecture/` deliverables and `<= 999`-line limits, (2) unique `SPEC-002-AR-*` / `ADR-*` / `ARCH-RISK-*` IDs, (3) 100% traceability to `SPEC-001`'s 35 modules, 122 FRs, and 16 NFRs, (4) all 5 ADRs remain `Proposed` until Phase D, (5) downstream `SPEC-003`–`069` mappings exist in `SPECIFICATION_REGISTER.md`, and (6) preservation of `SPEC-001` invariants. *(Structural validation does not prove architectural correctness; human architecture review remains mandatory.)*
