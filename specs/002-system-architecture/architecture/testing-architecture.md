# Testing Architecture

**Requirements:** `SPEC-002-AR-012`, `SPEC-002-AR-024` | **Scope:** All `17` Testing Categories

| Test Category | Tooling | Scope & Target Requirements | Spec Mapping |
| :--- | :--- | :--- | :--- |
| **1. Unit & 2. Component** | `Pytest`, `Vitest` + RTL | Domain services, schemas, UI states, `@xyflow/react` fixed-dim renders | `SPEC-003`, `005` |
| **3. Integration & 4. DB** | `Pytest` + Docker Postgres | Repository queries, constraints, transactions | `SPEC-004`, `006` |
| **5. Migration** | `Pytest` + Alembic | `upgrade`/`downgrade` round-trips on `platform` & `tenant_<id>` | `SPEC-006`, `007` |
| **6. Tenant Isolation** | `Pytest` (Tenant A vs B) | API, worker, `SET LOCAL search_path`, storage prefix denial (`0` leaks) | `SPEC-007`, `010` |
| **7. Authorization (RBAC)** | `Pytest` matrix | All `11` roles, `Client Reviewer` scope, `Platform Admin` denial (`BR-034`) | `SPEC-009`, `041` |
| **8. API Contract** | OpenAPI diff + `Zod` | `/api/v1` schema parity & error envelope (`SPEC-002-AR-011`) | `SPEC-003`, `005` |
| **9. Background Jobs** | `Pytest` + Valkey/Celery | Idempotency, retries, DLQ, cancellation (`SPEC-002-AR-010`) | `SPEC-015` |
| **10. Object Storage** | `Pytest` + SeaweedFS | 2-phase upload, SHA-256 mismatch reject, presigned TTL (`SPEC-002-AR-009`) | `SPEC-010` |
| **11. AI Gateway & 12. Mocks** | `Pytest` + `MockAIProvider` | Fail-closed ZDR, redaction, prompt-injection fixtures (`SPEC-002-AR-018`) | `SPEC-020` |
| **13. E2E & 14. Accessibility** | `Playwright` + `@clerk/testing` + `axe-core` | Core 19-step flows, 0 Critical/Serious WCAG AA errors (`SPEC-001-NFR-005`) | `SPEC-005`, `043` |
| **15. Performance** | `Lighthouse` + `SPEC-066` suite | Core Web Vitals, `< 300ms` graph read, `100/500/2000` schema benchmarks | `SPEC-044`, `066` |
| **16. Regression** | `MOD-16` independent suite | Automated retest & sandbox verification (`SPEC-002-AR-022`) | `SPEC-033`, `039` |
| **17. Backup & Restore** | `SPEC-065` drill | PITR + `pg_dump -n` + object-storage restore verification | `SPEC-065` |

- **Distinction:** Governance validators (`verify_governance.py`, `verify_spec_001.py`, `verify_spec_002.py`) verify structural documentation integrity; runtime verification begins in `SPEC-003`+.
