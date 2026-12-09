# SPEC-001: Non-Functional Requirements & Product Success Metrics

*(All numeric targets below are **provisional engineering targets** subject to validation in `SPEC-002`, `SPEC-066`, and pilot telemetry—not invented production benchmarks.)*

## 1. Non-Functional Requirements (`SPEC-001-NFR-001` – `SPEC-001-NFR-016`)

| ID | Category | Metric & Measurement Conditions | Provisional Target | Verification Method | Release | Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `SPEC-001-NFR-001` | **Performance** | P95 API read latency (100-node project); repo discovery time (≤ 50k LOC) | API < 300ms; Discovery < 5m | `Pytest` timing / `SPEC-066` load test | `v0.1.0`+ | Fast interactive triage |
| `SPEC-001-NFR-002` | **Reliability** | Idempotent async worker task completion without silent drops | 0 duplicate side effects on retry | `Pytest` retry/idempotency tests | `v0.1.0`+ | Deterministic assurance runs |
| `SPEC-001-NFR-003` | **Availability** | Managed SaaS API uptime (excluding planned maintenance) | ≥ 99.5% (Beta), ≥ 99.9% (GA) | Synthetic monitoring & SLO logs | `v0.8.0`+ | Reliable CI/CD release gates |
| `SPEC-001-NFR-004` | **Scalability** | Multi-tenant DB & worker concurrency under burst | Validated via `SPEC-066` benchmarks | `SPEC-066` benchmark suite | `v0.9.0` | Avoid unverified scaling assumptions |
| `SPEC-001-NFR-005` | **Accessibility** | Automated WCAG 2.1/2.2 AA violations on core UI | 0 Critical/Serious `axe-core` errors | `Playwright` + `axe-core` in CI | `v0.1.0`+ | Inclusive founder/client UX |
| `SPEC-001-NFR-006` | **Security** | Cross-tenant isolation, RBAC enforcement, SSRF block | 0 cross-tenant leaks; 100% 401/403 | `Pytest` isolation & security suite | `v0.1.0`+ | Core trust invariant |
| `SPEC-001-NFR-007` | **Privacy** | Redacted secrets in logs/exports; ZDR AI fail-closed | 0 unredacted secrets; 100% ZDR gate | `Pytest` redaction & ZDR tests | `v0.1.0`+ | Customer IP protection |
| `SPEC-001-NFR-008` | **Maintainability** | Manual source file line count ceiling | ≤ 999 lines/file (target 100–400) | `verify_governance.py` / CI | `v0.1.0`+ | Constitution Principle 6 |
| `SPEC-001-NFR-009` | **Modularity** | Domain module separation & zero circular imports | 0 circular domain dependencies | Import-linter / `ruff` in CI | `v0.1.0`+ | Clean modular monolith |
| `SPEC-001-NFR-010` | **Observability** | OpenTelemetry trace propagation Web → API → Worker | 100% requests carry `correlation_id` | OTel span integration test | `v0.1.0`+ | Debuggable async pipelines |
| `SPEC-001-NFR-011` | **Data Integrity** | SHA-256 checksum verification on private object storage artifacts & Passports | 100% mismatch rejection | `Pytest` checksum tests | `v0.1.0`+ | Tamper-evident evidence |
| `SPEC-001-NFR-012` | **Recoverability** | Backup restore drill RPO/RTO | Verified restore drill (`SPEC-065`) | `SPEC-065` restore drill | `v0.9.0` | Business continuity |
| `SPEC-001-NFR-013` | **Compatibility** | Modern desktop/mobile browsers (Chrome, Firefox, Safari, Edge) | Latest 2 major versions | `Playwright` cross-browser | `v0.1.0`+ | Consistent agency/client UX |
| `SPEC-001-NFR-014` | **i18n Readiness** | UTF-8, ISO-8601 UTC timestamps, externalized UI strings | 0 hardcoded locale assumptions | Code review & `Vitest` | `v0.1.0`+ | Global SaaS readiness |
| `SPEC-001-NFR-015` | **Cost Transparency** | Per-tenant AI token & run metering accuracy | 100% AI calls metered in ledger | `Pytest` AI ledger tests | `v0.2.0`+ | Margin & billing transparency |
| `SPEC-001-NFR-016` | **Auditability** | Immutable logs for auth, RBAC, exceptions, approvals | 100% sensitive actions logged | `Pytest` audit log assertions | `v0.1.0`+ | Enterprise & auditor trust |

## 2. Pilot Success Metrics (Hypotheses Pending Validation)
- **Time-to-First-Assurance:** < 10 minutes from project creation to initial Trust Map + findings.
- **Agency Milestone Acceptance:** ≥ 70% of pilot client projects complete `MOD-20` digital sign-off.
- **Pilot Retention:** ≥ 60% of pilot agencies run ShipProof on a 2nd client project.
