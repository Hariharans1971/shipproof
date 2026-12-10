# ShipProof — Canonical Specification Register (`SPEC-000` – `SPEC-069`)

**Last Updated:** 2026-12-09  
**Governing Standard:** [`REQUIREMENT_TRACEABILITY.md`](../governance/REQUIREMENT_TRACEABILITY.md)  
**Total Specifications:** 70 (`SPEC-000` through `SPEC-069`)

> **Note:** Future specification branches must NOT be created until their specification work begins.

---

## 1. Complete 70-Specification Register

| ID | Title | Product Module / Deliverable | Business Value | Target Version | Exact Git Branch | Dependencies | Deliverables | Acceptance Criteria Summary | Verification | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `SPEC-000` | Project Constitution & Engineering Governance | Governance Foundation | Enforces SDD, security, & quality | `v0.1.0` | `chore/000-project-constitution` | None | Constitution, 9 governance docs, 70-spec register, 20 skills, templates | All 70 IDs, 35 modules, 0 broken links | `verify_governance.py` | `Merged` (`fe0206b`, PR #1) |
| `SPEC-001` | Formal Product Specification | Requirements & Scope | Formalizes PRD & 35 modules | `v0.1.0` | `docs/001-product-specification` | `SPEC-000` | Formal `specs/001-*` FR/NFR/AC | 35 modules & 16 deliverables traced | Spec review + link check | `Merged` (`e9936ec`, PR #3 into `develop`) |
| `SPEC-002` | System Architecture | Architecture & ADRs | Validates tenancy, cache, S3, AI | `v0.1.0` | `docs/002-system-architecture` | `SPEC-001` | Validated ADRs 001–005, system diagrams | Valkey/Redis, S3, Clerk, tenancy decided | Architecture review | `Merged` (`f700812`, PR #6) |
| `SPEC-003` | Monorepo Foundation | Design system / Repo scaffold | Unified Turborepo + pnpm base | `v0.1.0` | `chore/003-monorepo-foundation` | `SPEC-002` | `apps/web`, `apps/api`, `apps/worker`, `packages/*` | Workspaces build & lint cleanly | `pnpm build` + `uv sync` | `Merged` (`4886b31`, PR #7) |
| `SPEC-004` | Local Docker Infrastructure | Staging / Local Infra | Reproducible local Postgres/S3/Valkey | `v0.1.0` | `chore/004-local-infrastructure` | `SPEC-003` | `compose.yaml` + healthchecks | All services boot & pass healthchecks | `docker compose up` smoke | `Merged` (`0acd6e4`, PR #8) |
| `SPEC-005` | CI & Quality Gates | CI/CD | Automated PR quality enforcement | `v0.1.0` | `chore/005-ci-quality-gates` | `SPEC-004` | GitHub Actions workflows & checks | Ruff, mypy, Pytest, Vitest, audit run | CI dry-run pass | `In Progress` |
| `SPEC-006` | Database Foundation | Database migrations | PostgreSQL + SQLAlchemy + Alembic | `v0.1.0` | `feat/006-database-foundation` | `SPEC-005` | Base ORM, `platform` schema, Alembic | Up/down migrations succeed | `pytest` migration tests | `Draft` |
| `SPEC-007` | Tenant Isolation | Workspaces (Isolation) | Strict `tenant_<id>` isolation | `v0.1.0` | `feat/007-tenant-isolation` | `SPEC-006` | Provisioner, `TenantContext`, pool reset | Cross-tenant leakage blocked | `pytest` isolation suite | `Draft` |
| `SPEC-008` | Authentication | Signup and signin | Secure Clerk Bearer JWT auth | `v0.1.0` | `feat/008-authentication` | `SPEC-007` | JWT JWKS verifier, user sync | Valid JWTs accepted; invalid rejected | `pytest` + `@clerk/testing` | `Draft` |
| `SPEC-009` | Server-Side RBAC | Enterprise controls (RBAC core) | Least-privilege backend authz | `v0.1.0` | `feat/009-rbac` | `SPEC-008` | `policies.py`, 6 roles, audit log | Unauthorized actions return 403 | `pytest` RBAC matrix | `Draft` |
| `SPEC-010` | Private Object Storage | Storage Foundation | Secure tenant-scoped S3 artifacts | `v0.1.0` | `feat/010-object-storage` | `SPEC-009` | Two-phase upload, presigned URLs, SHA-256 | Private bucket, checksums verified | `pytest` S3 integration | `Draft` |
| `SPEC-011` | Account Management & Onboarding | Account management, Account onboarding | Smooth user & org setup | `v0.1.0` | `feat/011-account-management` | `SPEC-010` | Profile, org onboarding wizard | Users create org & provision tenant | Playwright onboarding E2E | `Draft` |
| `SPEC-012` | Workspaces & Memberships | Workspaces | Multi-user org collaboration | `v0.1.0` | `feat/012-workspaces` | `SPEC-011` | Workspace CRUD, member invites | Invites & role assignments work | `pytest` + Vitest | `Draft` |
| `SPEC-013` | Design System & Public Web | Public landing, Product/Pricing/Docs pages, Design system | Commercial web presence & UI kit | `v0.1.0` | `feat/013-design-system-public-web` | `SPEC-003` | Landing, features, pricing, docs, UI kit | Responsive, accessible WCAG AA | Vitest + Playwright + axe | `Draft` |
| `SPEC-014` | Dashboard & Project Onboarding | Dashboard, Project onboarding, Project management | Core app registry & overview | `v0.1.0` | `feat/014-dashboard-project-onboarding` | `SPEC-012`, `SPEC-013` | App CRUD, target attestation, dashboard | Projects created with ownership proof | Playwright + `pytest` | `Draft` |
| `SPEC-015` | Background Worker & Provider Adapters | Background worker foundation, Provider adapter architecture, Notifications | Async jobs & clean adapters | `v0.1.0` | `feat/015-worker-and-adapters` | `SPEC-010` | Celery queues, base adapters, in-app alerts | Idempotent tenant-scoped tasks run | `pytest` worker tests | `Draft` |
| `SPEC-016` | GitHub Integration | Integrations (GitHub) | Repo read & PR status checks | `v0.2.0` | `feat/016-github-integration` | `SPEC-014`, `SPEC-015` | GitHub App connector, webhook verifier | Repos linked & PR checks posted | Webhook signature tests | `Draft` |
| `SPEC-017` | Application Discovery | Application discovery | Profiles stack, routes & deps | `v0.2.0` | `feat/017-application-discovery` | `SPEC-016` | Stack/route/manifest profiler | Accurate JSON profile generated | `pytest` fixture repos | `Draft` |
| `SPEC-018` | Application Trust Map UI | Application Digital Twin (Map v1) | Visual component & boundary map | `v0.2.0` | `feat/018-trust-map-ui` | `SPEC-017` | `@xyflow/react` interactive Trust Map | Nodes/edges render with status | Vitest + Playwright | `Draft` |
| `SPEC-019` | Assurance Graph Core | Application Digital Twin (Graph) | Links reqs, code, tests & findings | `v0.2.0` | `feat/019-assurance-graph` | `SPEC-017` | `assurance_nodes` & `edges` API | Graph queries return coverage | `pytest` graph tests | `Draft` |
| `SPEC-020` | AI Gateway Core | AI governance (Gateway) | ZDR-compliant LLM abstraction | `v0.2.0` | `feat/020-ai-gateway` | `SPEC-015` | OpenRouter/OpenAI/Anthropic/Gemini/Local | Fail-closed ZDR, OTel token ledger | `pytest` mocked LLM tests | `Draft` |
| `SPEC-021` | Requirements Intelligence | Requirements intelligence | Extracts testable reqs from PRDs | `v0.2.0` | `feat/021-requirements-intelligence` | `SPEC-019`, `SPEC-020` | Untrusted PRD/SOW parser | Structured reqs saved with provenance | `pytest` extraction tests | `Draft` |
| `SPEC-022` | Missing & Incomplete Feature Detection | Promise-to-Product verification | Detects stubs & unbuilt flows | `v0.2.0` | `feat/022-missing-feature-detection` | `SPEC-019`, `SPEC-021` | Stub/dead-route/unimplemented detector | Flags simulated missing features | `pytest` fixture checks | `Draft` |
| `SPEC-023` | Promise-to-Product Verification | Promise-to-Product verification | Maps promises to working code | `v0.2.0` | `feat/023-promise-to-product` | `SPEC-022` | Coverage matrix & status engine | Verified/Partial/Missing statuses | `pytest` + Playwright | `Draft` |
| `SPEC-024` | Reporting Core | Reporting | Structured assurance summaries | `v0.2.0` | `feat/024-reporting-core` | `SPEC-023` | Summary metrics & exportable JSON | Accurate counts matching DB | `pytest` report tests | `Draft` |
| `SPEC-025` | Notifications & Webhooks | Notifications | Alerts on scan & gate events | `v0.2.0` | `feat/025-notifications` | `SPEC-015` | Email/webhook/in-app notification rules | Events delivered & audited | `pytest` mock delivery | `Draft` |
| `SPEC-026` | Defensive Security Scanning | Defensive security | Static SAST/config/ASVS checks | `v0.3.0` | `feat/026-defensive-security` | `SPEC-017` | Defensive rule runner & SARIF import | No active exploit; findings normalized | `pytest` SARIF fixtures | `Draft` |
| `SPEC-027` | Dependency & License Audit | Defensive security | CVE & OSS license risk checks | `v0.3.0` | `feat/027-dependency-license-audit` | `SPEC-017` | `pip-audit`/OSV & license analyzer | Flags CVEs & copyleft risks | `pytest` manifest tests | `Draft` |
| `SPEC-028` | Code Quality & Maintainability | Code quality | Complexity, lint & size checks | `v0.3.0` | `feat/028-code-quality` | `SPEC-017` | Quality scorer & 999-line check | Maintainability score computed | `pytest` fixture repos | `Draft` |
| `SPEC-029` | Automated Functional QA | Functional QA | Sandboxed Playwright E2E/API QA | `v0.3.0` | `feat/029-functional-qa` | `SPEC-015`, `SPEC-019` | Isolated Playwright runner + SSRF block | Traces/screenshots saved to S3 | Sandbox integration test | `Draft` |
| `SPEC-030` | Manual QA Checklists | Manual QA | Guided human UAT with evidence | `v0.3.0` | `feat/030-manual-qa` | `SPEC-019` | Step-by-step checklists + uploads | Pass/fail/skip + S3 screenshots | Playwright E2E | `Draft` |
| `SPEC-031` | Unified Findings Management | Unified findings | Deduplicated triage inbox | `v0.3.0` | `feat/031-unified-findings` | `SPEC-026`, `SPEC-027`, `SPEC-028`, `SPEC-029`, `SPEC-030` | Normalized findings, dedup, triage | Severity/status/owner persisted | `pytest` + Vitest | `Draft` |
| `SPEC-032` | AI Remediation Guidance | AI remediation guidance | Plain-English fix explanations | `v0.3.0` | `feat/032-ai-remediation-guidance` | `SPEC-020`, `SPEC-031` | Evidence-grounded AI explanations | Prompt-injection safe; human-readable | `pytest` mocked AI | `Draft` |
| `SPEC-033` | Basic Independent Verification & Release Gate | Independent verification, Release readiness | MVP retesting & Go/No-Go gate | `v0.3.0` | `feat/033-release-readiness-mvp` | `SPEC-023`, `SPEC-031` | Basic retest runner + policy gate | Ready/Conditional/Blocked verdict | `pytest` gate tests | `Draft` |
| `SPEC-034` | Evidence Passport v1 | Evidence Passport | Portable JSON/PDF proof bundle | `v0.3.0` | `feat/034-evidence-passport-v1` | `SPEC-033` | Checksummed JSON/PDF export | Includes scope, timestamp, disclaimers | `pytest` + PDF check | `Draft` |
| `SPEC-035` | MVP Staging & Release Hardening | Staging environments, Production verification | `v0.3.0` MVP release readiness | `v0.3.0` | `release/0.3.0` | `SPEC-032`, `SPEC-034` | Staging deploy, backup drill, MVP tag | All MVP ACs verified | Full regression + isolation | `Draft` |
| `SPEC-036` | Application Digital Twin v2 | Application Digital Twin | Expected vs observed state model | `v0.4.0` | `feat/036-digital-twin` | `SPEC-019`, `SPEC-029` | Behavioral state & route drift model | Detects undocumented/drifted routes | `pytest` twin tests | `Draft` |
| `SPEC-037` | Modular Test Packs | Modular test packs | Reusable Auth/RBAC/Tenant packs | `v0.4.0` | `feat/037-modular-test-packs` | `SPEC-029` | Parameterized Playwright/API packs | Packs execute against approved targets | Sandbox pack tests | `Draft` |
| `SPEC-038` | Change Intelligence | Change intelligence | PR diff blast-radius prediction | `v0.4.0` | `feat/038-change-intelligence` | `SPEC-016`, `SPEC-019` | Diff-to-Assurance-Graph mapper | Recommends impacted test packs | `pytest` diff tests | `Draft` |
| `SPEC-039` | Independent Regression Verification | Independent verification | Automated fix re-verification | `v0.4.0` | `feat/039-independent-verification` | `SPEC-037`, `SPEC-038` | Targeted regression re-run engine | Confirms fix without regressions | `pytest` + Playwright | `Draft` |
| `SPEC-040` | Signed Evidence Passport v2 | Evidence Passport | Cryptographically signed dossiers | `v0.5.0` | `feat/040-signed-passport-v2` | `SPEC-034` | Signed manifest & verification endpoint | Tampering detected immediately | `pytest` signature tests | `Draft` |
| `SPEC-041` | Client Acceptance Workspace | Client acceptance | Scoped client UAT & sign-off | `v0.5.0` | `feat/041-client-acceptance` | `SPEC-009`, `SPEC-030`, `SPEC-040` | `Client Reviewer` portal & sign-off | Scoped access + immutable sign-off | Playwright RBAC E2E | `Draft` |
| `SPEC-042` | Software Ownership & Handover | Software ownership and handover | Agency-to-buyer handover kit | `v0.5.0` | `feat/042-ownership-handover` | `SPEC-041` | Repo, secrets, license, infra checklist | 100% handover items evidenced | Playwright E2E | `Draft` |
| `SPEC-043` | Experience Assurance (Accessibility) | Experience assurance | Automated WCAG 2.1/2.2 checks | `v0.5.0` | `feat/043-experience-assurance` | `SPEC-029` | `axe-core` runner inside Playwright | WCAG violations mapped to findings | `pytest` + `axe-core` | `Draft` |
| `SPEC-044` | Performance Assurance | Performance | Core Web Vitals & API budgets | `v0.5.0` | `feat/044-performance-assurance` | `SPEC-029` | `Lighthouse` runner & budget gates | Scores/vitals stored & gated | `pytest` + Lighthouse | `Draft` |
| `SPEC-045` | CI/CD Release Gates | Integrations (CI/CD) | Blocking pipeline release gates | `v0.5.0` | `feat/045-cicd-release-gates` | `SPEC-016`, `SPEC-033` | GitHub Actions / generic webhook gate | Fails CI on `Blocked` verdict | CI integration test | `Draft` |
| `SPEC-046` | Pilot Release Hardening | Production verification | `v0.5.0` Pilot milestone | `v0.5.0` | `release/0.5.0` | `SPEC-042`, `SPEC-043`, `SPEC-044`, `SPEC-045` | Pilot verification & changelog | All Pilot ACs verified | Full Pilot regression | `Draft` |
| `SPEC-047` | Controlled Safe Fix Sandbox | Controlled Safe Fix Sandbox | Isolated candidate fix staging | `v0.6.0` | `feat/047-safe-fix-sandbox` | `SPEC-032`, `SPEC-039` | Ephemeral sandbox branch/container | Candidate diffs require human approval | Sandbox isolation test | `Draft` |
| `SPEC-048` | Sandbox Regression Auto-Verify | Independent verification | Auto-tests candidate sandbox fixes | `v0.6.0` | `feat/048-sandbox-regression` | `SPEC-047` | Runs impacted packs on candidate fix | Blocks promotion if tests fail | `pytest` regression suite | `Draft` |
| `SPEC-049` | Continuous Application Monitoring | Continuous monitoring | Post-release synthetic & drift checks | `v0.6.0` | `feat/049-continuous-monitoring` | `SPEC-036`, `SPEC-037` | Scheduled Celery synthetic checks | Alerts on uptime/drift failures | `pytest` scheduler tests | `Draft` |
| `SPEC-050` | AI Governance & Accountability | AI governance | Tracks AI provenance & ZDR policy | `v0.7.0` | `feat/050-ai-governance` | `SPEC-020` | Model ledger, ZDR audit, approval log | 100% AI calls attributed & audited | `pytest` ledger tests | `Draft` |
| `SPEC-051` | AI Application Evaluation | AI evaluation | Evaluates target app LLM features | `v0.7.0` | `feat/051-ai-evaluation` | `SPEC-020`, `SPEC-029` | Prompt regression, safety, RAG evals | Eval scores linked to Assurance Graph | `pytest` mocked evals | `Draft` |
| `SPEC-052` | Privacy Readiness | Privacy readiness | PII, retention & consent checks | `v0.7.0` | `feat/052-privacy-readiness` | `SPEC-026`, `SPEC-031` | Privacy posture & data-flow checks | Findings mapped to privacy controls | `pytest` fixture checks | `Draft` |
| `SPEC-053` | Compliance Evidence (ASVS/GDPR) | Compliance evidence | Maps evidence to ASVS & GDPR | `v0.7.0` | `feat/053-compliance-asvs-gdpr` | `SPEC-052` | Control-to-evidence mapper | Exportable ASVS/GDPR matrix | `pytest` mapping tests | `Draft` |
| `SPEC-054` | Integrations Hub (Linear/Jira/Slack) | Integrations | Two-way ticket & alert sync | `v0.7.0` | `feat/054-integrations-hub` | `SPEC-016`, `SPEC-025` | Linear, Jira, Slack adapters | Issues ingested & findings synced | Mocked adapter tests | `Draft` |
| `SPEC-055` | Advanced Reporting & Executive Views | Reporting | Cross-app portfolio trends | `v0.8.0` | `feat/055-advanced-reporting` | `SPEC-024`, `SPEC-053` | Trend charts & executive PDFs | Accurate multi-app aggregations | `pytest` + Vitest | `Draft` |
| `SPEC-056` | Billing & Subscriptions | Billing | Commercial plans & checkout | `v0.8.0` | `feat/056-billing-subscriptions` | `SPEC-011` | Payment provider adapter & tiers | Plan upgrades/downgrades enforced | Webhook & RBAC tests | `Draft` |
| `SPEC-057` | Usage Metering & Quotas | Billing | Enforces run & LLM token quotas | `v0.8.0` | `feat/057-usage-metering` | `SPEC-020`, `SPEC-056` | Quota counter & soft/hard caps | Over-quota runs blocked cleanly | `pytest` quota tests | `Draft` |
| `SPEC-058` | Platform Administration | Platform administration | Operator health, queues & flags | `v0.8.0` | `feat/058-platform-admin` | `SPEC-009`, `SPEC-057` | Internal admin console & feature flags | Strictly isolated to platform ops | `pytest` authz tests | `Draft` |
| `SPEC-059` | Enterprise Controls (SSO/SCIM) | Enterprise controls | Enterprise identity & audit | `v0.8.0` | `feat/059-enterprise-sso-scim` | `SPEC-008`, `SPEC-009` | SAML/OIDC SSO & SCIM provisioning | Enterprise orgs sync & enforce SSO | Auth integration tests | `Draft` |
| `SPEC-060` | Application Cost Intelligence | Cost intelligence | Infra & LLM unit-cost modeling | `v0.9.0` | `feat/060-cost-intelligence` | `SPEC-057` | Cost estimator & per-feature ledger | Projected vs actual spend tracked | `pytest` cost tests | `Draft` |
| `SPEC-061` | Full Compliance Evidence (SOC2/ISO) | Compliance evidence | SOC 2 & ISO 27001 evidence packs | `v0.9.0` | `feat/061-compliance-soc2-iso` | `SPEC-053` | SOC 2 / ISO 27001 control mapping | Auditor-ready evidence export | `pytest` export tests | `Draft` |
| `SPEC-062` | Dedicated-DB Enterprise Isolation | Enterprise controls | Physical DB-per-tenant tier | `v0.9.0` | `feat/062-dedicated-db-isolation` | `SPEC-007`, `SPEC-059` | Encrypted per-tenant DSN router | Enterprise tenant routed to own DB | Cross-DB isolation test | `Draft` |
| `SPEC-063` | Custom Policy Engine | Enterprise controls | Org-specific release gate rules | `v0.9.0` | `feat/063-custom-policy-engine` | `SPEC-033`, `SPEC-059` | Declarative policy-as-code gates | Custom rules block/allow releases | `pytest` policy tests | `Draft` |
| `SPEC-064` | Multi-Region & Data Residency | Enterprise controls | EU/US regional data pinning | `v0.9.0` | `feat/064-data-residency` | `SPEC-010`, `SPEC-062` | Region-pinned DB, S3 & ZDR AI routing | Zero cross-region data egress | Residency audit test | `Draft` |
| `SPEC-065` | Backup, DR & Operational Runbooks | Backup and recovery | Tested PITR, restore & failover | `v0.9.0` | `feat/065-backup-dr-runbooks` | `SPEC-006`, `SPEC-010` | Automated backup drills & runbooks | Verified RTO/RPO restore drill | Restore drill evidence | `Draft` |
| `SPEC-066` | Performance & Scale Benchmarks | Performance | Multi-tenant schema & queue scale | `v0.9.0` | `feat/066-scale-benchmarks` | `SPEC-007`, `SPEC-015` | Postgres schema & Celery benchmarks | Benchmarks recorded & bottlenecks fixed | Load test report | `Draft` |
| `SPEC-067` | External Security & Pen-Test Readiness | Defensive security | Independent security review | `v0.9.0` | `feat/067-security-hardening` | `SPEC-065`, `SPEC-066` | ASVS L2 audit & remediation | 0 open Critical/High findings | Security sign-off | `Draft` |
| `SPEC-068` | Production Deployment & GA Docs | Production deployment | Prod infra, runbooks & user docs | `v1.0.0` | `feat/068-production-deployment` | `SPEC-067` | Prod IaC, rollback plan, GA docs | Staging-to-prod rehearsal passes | Deployment dry-run | `Draft` |
| `SPEC-069` | `v1.0.0` General Availability Release | Production verification | Verified GA commercial launch | `v1.0.0` | `release/1.0.0` | `SPEC-068` | Final QA, release tag `v1.0.0`, notes | All GA ACs & human approvals met | Full GA verification | `Draft` |

---

## 2. Explicit Engineering Deliverable Traceability (16 Items)

| Engineering / Product Deliverable | Mapped Specification(s) | Target Version |
| :--- | :--- | :--- |
| Public landing website | `SPEC-013` | `v0.1.0` |
| Product and feature pages | `SPEC-013` | `v0.1.0` |
| Pricing and documentation pages | `SPEC-013` | `v0.1.0` |
| Signup and signin | `SPEC-008`, `SPEC-011` | `v0.1.0` |
| Account onboarding | `SPEC-011` | `v0.1.0` |
| Design system | `SPEC-003`, `SPEC-013` | `v0.1.0` |
| Dashboard | `SPEC-014` | `v0.1.0` |
| Project management | `SPEC-014` | `v0.1.0` |
| Background worker foundation | `SPEC-015` | `v0.1.0` |
| Provider adapter architecture | `SPEC-015`, `SPEC-020` | `v0.1.0` / `v0.2.0` |
| Database migrations | `SPEC-006`, `SPEC-007` | `v0.1.0` |
| CI/CD | `SPEC-005`, `SPEC-045` | `v0.1.0` / `v0.5.0` |
| Staging environments | `SPEC-004`, `SPEC-035` | `v0.1.0` / `v0.3.0` |
| Production deployment | `SPEC-068` | `v1.0.0` |
| Backup and recovery | `SPEC-065` | `v0.9.0` |
| Production verification | `SPEC-035`, `SPEC-046`, `SPEC-069` | `v0.3.0` / `v0.5.0` / `v1.0.0` |
