# ShipProof Engineering Constitution

- **Constitution Version:** `1.0.0`
- **Ratification Status:** Ratified by Human Approval (`2026-12-09`, `SPEC-000`)
- **Last Amendment Date:** `2026-12-09`
- **Canonical Governance Bridge:** [`AGENTS.md`](../../AGENTS.md)

---

## 1. Purpose & Supremacy

This Constitution defines the non-negotiable engineering, architectural, security, privacy, quality, and operational principles governing all human and AI-assisted work on **ShipProof**. Technology-specific selections remain **Proposed** in `docs/adr/` until validated by `SPEC-002: System Architecture`.

---

## 2. Mandatory Engineering Principles (1–28)

### Specification & Traceability
1. **Specification-First Development:** No application, database, or infrastructure code may be written without an approved `SPEC-XXX` specification.
2. **Requirement Traceability:** Every feature, requirement, acceptance criterion, task, and test must use globally traceable IDs (`SPEC-XXX-FR-NNN`, `NFR`, `AC`, `TASK`, `TEST`) linked to a branch, PR, and release version.

### Architecture & Code Organization
3. **Modular Architecture:** Follow a modular monorepo (`apps/web`, `apps/api`, `apps/worker`, `packages/*`) with clear frontend, backend, worker, and infrastructure boundaries.
4. **Domain-Driven Organization:** Organize backend and frontend modules by business domain rather than technical layer alone.
5. **Separation of Responsibilities:** Keep routing, validation schemas, ORM models, repositories, domain services, authorization policies, and tests strictly separated; avoid circular dependencies and duplicated business logic.
6. **Maintainable Source Files:** **Maximum 999 lines per manually maintained source file** (target 100–400 lines where practical; never split artificially; lockfiles, generated OpenAPI/TS clients, compiled build artifacts, and upstream third-party Spec Kit assets in `.specify/` and `.agents/skills/speckit-*/` are explicit exceptions).
7. **Type Safety:** Enforce strict static typing across Python (`mypy`) and TypeScript (`tsc --noEmit`, `Zod`, `Pydantic`).

### Database, Tenancy & Storage
8. **Database Integrity:** Use PostgreSQL with explicit constraints, foreign keys, and transaction boundaries (see proposed `ADR-002`).
9. **Tenant Isolation:** Schema-per-tenant (`platform` + `tenant_<id>`) remains **Proposed pending `SPEC-002`**. Every tenant-scoped query/worker must bind an explicit `TenantContext` and pass automated cross-tenant isolation tests.
10. **Backend RBAC:** Enforce independent server-side RBAC (`policies.py`) on every protected endpoint and worker task; never rely on frontend-only checks.
11. **Resource-Level Authorization:** Schema separation alone is never sufficient authorization; verify both tenant membership and resource ownership/permissions.
12. **Private Object Storage:** Store large binary artifacts in private S3-compatible object storage under tenant-scoped keys, with identifiers, paths, checksums, and retention metadata in PostgreSQL (see proposed `ADR-005`).
13. **API Contracts:** Maintain explicit, versioned, schema-validated API contracts (`OpenAPI` / `Pydantic` / `Zod`).
14. **Database Migrations:** All schema changes must use reversible, verified `Alembic` migrations tested in CI before merge.

### AI, Security & Privacy
15. **AI Provider Governance:** Route all LLM calls through a provider-independent AI Gateway (OpenRouter and approved providers per `ADR-004`); verify endpoint privacy/ZDR policies and **fail closed** when data-handling requirements cannot be satisfied.
16. **Customer Data Protection:** Treat uploaded PRDs/SOWs, repository contents, SARIF inputs, and LLM responses as untrusted data; enforce private artifacts, evidence redaction, and zero unauthorized customer data transfers or model training.
17. **Defensive Security Assurance:** Conduct defensive static analysis, dependency/license checks, configuration checks, controlled synthetic fixtures, approved assessment imports, and authorized functional QA only. **Never implement autonomous exploitation, unrestricted live-target testing, or unsupported security guarantees.**
18. **Reproducible Verification Evidence:** Never fabricate AI findings or verification evidence; distinguish `passed`, `failed`, `skipped`, `inconclusive`, and `untested` results.

### Quality, Testing & Observability
19. **Automated & Manual Testing:** Enforce unit, integration, E2E, API contract, tenant isolation, RBAC, migration, regression, and independent verification tests with deterministic AI mocks in CI.
20. **Accessibility:** Enforce WCAG 2.1/2.2 accessibility verification (`axe-core` / Playwright) for user-facing interfaces.
21. **Performance:** Enforce Core Web Vitals and API latency budgets (`Lighthouse` / benchmarks) prior to Pilot/GA releases.
22. **Observability:** Emit OpenTelemetry traces, structured JSON logs, error telemetry, and AI token/cost usage records.

### Supply Chain, Git, Docs & Production
23. **Dependency Management:** Pin lockfiles (`pnpm-lock.yaml`, `uv.lock`), run `pip-audit` and `pnpm audit`, and reject unverified remote install scripts.
24. **License Compliance:** Enforce [`LICENSE_REGISTER.md`](../../docs/research/LICENSE_REGISTER.md) (avoid AGPL/SSPL in ShipProof source; prefer Valkey BSD-3-Clause and SeaweedFS/RustFS Apache-2.0).
25. **Git Governance:** Follow `main` / `develop` + one branch per specification, Conventional Commits, SemVer, PR reviews, and no destructive Git operations.
26. **Documentation:** Keep `specs/`, `docs/governance/`, `docs/adr/`, and `PROJECT_STATUS.md` synchronized with actual verified state.
27. **Backup & Recovery:** Maintain PITR/WAL backups, encrypted snapshots, and tested tenant export/deletion/recovery procedures.
28. **Production Release Governance:** Enforce CI/CD quality gates, environment separation, rollback procedures, operational runbooks, and **explicit human approval** for all merges and production deployments.

---

## 3. Approval Gates & Compliance Verification

- **Six Distinct Gates:** Requirements Approval → Architecture Approval → Implementation Authorization → Verification Completion → Merge Approval → Deployment Approval.
- **Compliance Verification:** Automated CI checks (`verify_governance.py`, `ruff`, `mypy`, `pytest`, `pnpm lint`, `pnpm typecheck`, `vitest`, `pip-audit`) plus human PR review against `.github/PULL_REQUEST_TEMPLATE.md`.

## 4. Amendment Procedure

1. Submit a written Change Request per [`CHANGE_MANAGEMENT.md`](../../docs/governance/CHANGE_MANAGEMENT.md) detailing rationale and affected specs.
2. Obtain explicit human ratification.
3. Increment Constitution Version (SemVer), update `Last Amendment Date`, and record in `CHANGELOG.md`.
