# SPEC-001: Feature Inventory (`MOD-01` – `MOD-35`)

Every feature across all 35 modules has a unique `MOD-XX-FEAT-XXX` identifier mapped 1:1 to its dedicated `SPEC-001-FR-XXX` (in [feature-requirements-core.md](./feature-requirements-core.md), [feature-requirements-assurance.md](./feature-requirements-assurance.md), [feature-requirements-delivery.md](./feature-requirements-delivery.md), [feature-requirements-governance.md](./feature-requirements-governance.md)), dedicated `SPEC-001-AC-MODXX-YY` (in [feature-acceptance-criteria.md](./feature-acceptance-criteria.md)), target implementation `SPEC-XXX`, and initial release version.

| Feature ID | Module | Feature Name | FR ID | AC ID | Implementation Spec | Release |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `MOD-01-FEAT-001` | `MOD-01` | User signup & signin | `SPEC-001-FR-001` | `SPEC-001-AC-MOD01-01` | `SPEC-008`, `SPEC-011` | `v0.1.0` |
| `MOD-01-FEAT-002` | `MOD-01` | MFA & session management | `SPEC-001-FR-036` | `SPEC-001-AC-MOD01-02` | `SPEC-008` | `v0.1.0` |
| `MOD-01-FEAT-003` | `MOD-01` | Profile & notification preferences | `SPEC-001-FR-037` | `SPEC-001-AC-MOD01-03` | `SPEC-011` | `v0.1.0` |
| `MOD-01-FEAT-004` | `MOD-01` | Account export & deletion | `SPEC-001-FR-038` | `SPEC-001-AC-MOD01-04` | `SPEC-011` | `v0.1.0` |
| `MOD-02-FEAT-001` | `MOD-02` | Tenant-isolated workspace CRUD & switcher | `SPEC-001-FR-002` | `SPEC-001-AC-MOD02-01` | `SPEC-007`, `SPEC-012` | `v0.1.0` |
| `MOD-02-FEAT-002` | `MOD-02` | Member invite & RBAC assignment | `SPEC-001-FR-039` | `SPEC-001-AC-MOD02-02` | `SPEC-009`, `SPEC-012` | `v0.1.0` |
| `MOD-02-FEAT-003` | `MOD-02` | Workspace data export & deletion | `SPEC-001-FR-040` | `SPEC-001-AC-MOD02-03` | `SPEC-007`, `SPEC-012` | `v0.1.0` |
| `MOD-02-FEAT-004` | `MOD-02` | Workspace audit log viewer | `SPEC-001-FR-041` | `SPEC-001-AC-MOD02-04` | `SPEC-009`, `SPEC-012` | `v0.1.0` |
| `MOD-03-FEAT-001` | `MOD-03` | Project CRUD & dashboard | `SPEC-001-FR-003` | `SPEC-001-AC-MOD03-01` | `SPEC-014` | `v0.1.0` |
| `MOD-03-FEAT-002` | `MOD-03` | Authorized repo & staging environment registration | `SPEC-001-FR-042` | `SPEC-001-AC-MOD03-02` | `SPEC-014` | `v0.1.0` |
| `MOD-03-FEAT-003` | `MOD-03` | Target ownership attestation | `SPEC-001-FR-043` | `SPEC-001-AC-MOD03-03` | `SPEC-014` | `v0.1.0` |
| `MOD-03-FEAT-004` | `MOD-03` | Onboarding checklist | `SPEC-001-FR-044` | `SPEC-001-AC-MOD03-04` | `SPEC-014` | `v0.1.0` |
| `MOD-04-FEAT-001` | `MOD-04` | Stack & manifest profiler | `SPEC-001-FR-004` | `SPEC-001-AC-MOD04-01` | `SPEC-017` | `v0.2.0` |
| `MOD-04-FEAT-002` | `MOD-04` | Route, API & entrypoint extractor | `SPEC-001-FR-045` | `SPEC-001-AC-MOD04-02` | `SPEC-017` | `v0.2.0` |
| `MOD-04-FEAT-003` | `MOD-04` | Dependency & integration inventory | `SPEC-001-FR-046` | `SPEC-001-AC-MOD04-03` | `SPEC-017` | `v0.2.0` |
| `MOD-04-FEAT-004` | `MOD-04` | Confidence tagging (observed vs. inferred) | `SPEC-001-FR-047` | `SPEC-001-AC-MOD04-04` | `SPEC-017` | `v0.2.0` |
| `MOD-05-FEAT-001` | `MOD-05` | Interactive Trust Map UI | `SPEC-001-FR-005` | `SPEC-001-AC-MOD05-01` | `SPEC-018` | `v0.2.0` |
| `MOD-05-FEAT-002` | `MOD-05` | Application Assurance Graph engine | `SPEC-001-FR-048` | `SPEC-001-AC-MOD05-02` | `SPEC-019` | `v0.2.0` |
| `MOD-05-FEAT-003` | `MOD-05` | Behavioral Digital Twin & drift detection | `SPEC-001-FR-049` | `SPEC-001-AC-MOD05-03` | `SPEC-036` | `v0.4.0` |
| `MOD-05-FEAT-004` | `MOD-05` | Evidence freshness & invalidation propagation | `SPEC-001-FR-050` | `SPEC-001-AC-MOD05-04` | `SPEC-019` | `v0.2.0` |
| `MOD-06-FEAT-001` | `MOD-06` | Defensive SAST & config checks | `SPEC-001-FR-006` | `SPEC-001-AC-MOD06-01` | `SPEC-026` | `v0.3.0` |
| `MOD-06-FEAT-002` | `MOD-06` | Dependency & OSS license audit | `SPEC-001-FR-051` | `SPEC-001-AC-MOD06-02` | `SPEC-027` | `v0.3.0` |
| `MOD-06-FEAT-003` | `MOD-06` | Redacted secret detection & SARIF import | `SPEC-001-FR-052` | `SPEC-001-AC-MOD06-03` | `SPEC-026` | `v0.3.0` |
| `MOD-06-FEAT-004` | `MOD-06` | OWASP ASVS baseline mapping | `SPEC-001-FR-053` | `SPEC-001-AC-MOD06-04` | `SPEC-026`, `SPEC-067` | `v0.3.0` |
| `MOD-07-FEAT-001` | `MOD-07` | Maintainability & complexity analyzer | `SPEC-001-FR-007` | `SPEC-001-AC-MOD07-01` | `SPEC-028` | `v0.3.0` |
| `MOD-07-FEAT-002` | `MOD-07` | File-size & dead-code detector | `SPEC-001-FR-054` | `SPEC-001-AC-MOD07-02` | `SPEC-028` | `v0.3.0` |
| `MOD-07-FEAT-003` | `MOD-07` | Quality trend scoring | `SPEC-001-FR-055` | `SPEC-001-AC-MOD07-03` | `SPEC-028` | `v0.3.0` |
| `MOD-08-FEAT-001` | `MOD-08` | Sandboxed Playwright E2E runner | `SPEC-001-FR-008` | `SPEC-001-AC-MOD08-01` | `SPEC-029` | `v0.3.0` |
| `MOD-08-FEAT-002` | `MOD-08` | API contract & smoke verification | `SPEC-001-FR-056` | `SPEC-001-AC-MOD08-02` | `SPEC-029` | `v0.3.0` |
| `MOD-08-FEAT-003` | `MOD-08` | Trace & screenshot artifact capture to S3 | `SPEC-001-FR-057` | `SPEC-001-AC-MOD08-03` | `SPEC-029` | `v0.3.0` |
| `MOD-09-FEAT-001` | `MOD-09` | Guided manual QA checklist runner | `SPEC-001-FR-009` | `SPEC-001-AC-MOD09-01` | `SPEC-030` | `v0.3.0` |
| `MOD-09-FEAT-002` | `MOD-09` | Manual evidence upload & annotation | `SPEC-001-FR-058` | `SPEC-001-AC-MOD09-02` | `SPEC-030` | `v0.3.0` |
| `MOD-09-FEAT-003` | `MOD-09` | Requirement-linked UAT sign-off | `SPEC-001-FR-059` | `SPEC-001-AC-MOD09-03` | `SPEC-030` | `v0.3.0` |
| `MOD-10-FEAT-001` | `MOD-10` | Domain test pack catalog | `SPEC-001-FR-010` | `SPEC-001-AC-MOD10-01` | `SPEC-037` | `v0.4.0` |
| `MOD-10-FEAT-002` | `MOD-10` | Parameterized pack configuration & execution | `SPEC-001-FR-060` | `SPEC-001-AC-MOD10-02` | `SPEC-037` | `v0.4.0` |
| `MOD-10-FEAT-003` | `MOD-10` | Custom workspace test pack templates | `SPEC-001-FR-061` | `SPEC-001-AC-MOD10-03` | `SPEC-037` | `v0.4.0` |
| `MOD-11-FEAT-001` | `MOD-11` | Untrusted requirement document ingestion | `SPEC-001-FR-011` | `SPEC-001-AC-MOD11-01` | `SPEC-021` | `v0.2.0` |
| `MOD-11-FEAT-002` | `MOD-11` | Structured requirement extraction & human review | `SPEC-001-FR-062` | `SPEC-001-AC-MOD11-02` | `SPEC-021` | `v0.2.0` |
| `MOD-11-FEAT-003` | `MOD-11` | Requirement revision history | `SPEC-001-FR-063` | `SPEC-001-AC-MOD11-03` | `SPEC-021` | `v0.2.0` |
| `MOD-11-FEAT-004` | `MOD-11` | Issue tracker import sync | `SPEC-001-FR-064` | `SPEC-001-AC-MOD11-04` | `SPEC-021`, `SPEC-054` | `v0.2.0` |
| `MOD-12-FEAT-001` | `MOD-12` | Missing & incomplete feature detector | `SPEC-001-FR-012` | `SPEC-001-AC-MOD12-01` | `SPEC-022` | `v0.2.0` |
| `MOD-12-FEAT-002` | `MOD-12` | Promise-to-Product coverage matrix | `SPEC-001-FR-065` | `SPEC-001-AC-MOD12-02` | `SPEC-023` | `v0.2.0` |
| `MOD-12-FEAT-003` | `MOD-12` | Requirement revision comparison | `SPEC-001-FR-066` | `SPEC-001-AC-MOD12-03` | `SPEC-023` | `v0.2.0` |
| `MOD-12-FEAT-004` | `MOD-12` | Human review & justification override | `SPEC-001-FR-067` | `SPEC-001-AC-MOD12-04` | `SPEC-023` | `v0.2.0` |
| `MOD-13-FEAT-001` | `MOD-13` | Finding normalization & deduplication | `SPEC-001-FR-013` | `SPEC-001-AC-MOD13-01` | `SPEC-031` | `v0.3.0` |
| `MOD-13-FEAT-002` | `MOD-13` | Triage, assignment & exception workflow | `SPEC-001-FR-068` | `SPEC-001-AC-MOD13-02` | `SPEC-031` | `v0.3.0` |
| `MOD-13-FEAT-003` | `MOD-13` | Two-way issue sync | `SPEC-001-FR-069` | `SPEC-001-AC-MOD13-03` | `SPEC-031`, `SPEC-054` | `v0.3.0` |
| `MOD-14-FEAT-001` | `MOD-14` | Plain-English & technical finding explanations | `SPEC-001-FR-014` | `SPEC-001-AC-MOD14-01` | `SPEC-032` | `v0.3.0` |
| `MOD-14-FEAT-002` | `MOD-14` | Suggested remediation & reviewable diff guidance | `SPEC-001-FR-070` | `SPEC-001-AC-MOD14-02` | `SPEC-032` | `v0.3.0` |
| `MOD-14-FEAT-003` | `MOD-14` | User feedback rating on guidance helpfulness | `SPEC-001-FR-071` | `SPEC-001-AC-MOD14-03` | `SPEC-032` | `v0.3.0` |
| `MOD-15-FEAT-001` | `MOD-15` | Isolated fix sandbox staging | `SPEC-001-FR-015` | `SPEC-001-AC-MOD15-01` | `SPEC-047` | `v0.6.0` |
| `MOD-15-FEAT-002` | `MOD-15` | Human approval & rejection gate | `SPEC-001-FR-072` | `SPEC-001-AC-MOD15-02` | `SPEC-047` | `v0.6.0` |
| `MOD-15-FEAT-003` | `MOD-15` | Rollback & diff audit | `SPEC-001-FR-073` | `SPEC-001-AC-MOD15-03` | `SPEC-047` | `v0.6.0` |
| `MOD-15-FEAT-004` | `MOD-15` | PR draft export to GitHub | `SPEC-001-FR-074` | `SPEC-001-AC-MOD15-04` | `SPEC-047` | `v0.6.0` |
| `MOD-16-FEAT-001` | `MOD-16` | MVP basic independent retest trigger & evidence | `SPEC-001-FR-016` | `SPEC-001-AC-MOD16-01` | `SPEC-033` | `v0.3.0` |
| `MOD-16-FEAT-002` | `MOD-16` | Targeted regression suite execution | `SPEC-001-FR-075` | `SPEC-001-AC-MOD16-02` | `SPEC-039` | `v0.4.0` |
| `MOD-16-FEAT-003` | `MOD-16` | Automated sandbox fix verification | `SPEC-001-FR-076` | `SPEC-001-AC-MOD16-03` | `SPEC-048` | `v0.6.0` |
| `MOD-16-FEAT-004` | `MOD-16` | Verification history & regression diff | `SPEC-001-FR-077` | `SPEC-001-AC-MOD16-04` | `SPEC-039` | `v0.4.0` |
| `MOD-17-FEAT-001` | `MOD-17` | PR diff impact analyzer | `SPEC-001-FR-017` | `SPEC-001-AC-MOD17-01` | `SPEC-038` | `v0.4.0` |
| `MOD-17-FEAT-002` | `MOD-17` | Targeted test & evidence invalidation recommender | `SPEC-001-FR-078` | `SPEC-001-AC-MOD17-02` | `SPEC-038` | `v0.4.0` |
| `MOD-17-FEAT-003` | `MOD-17` | PR risk summary comment | `SPEC-001-FR-079` | `SPEC-001-AC-MOD17-03` | `SPEC-038` | `v0.4.0` |
| `MOD-18-FEAT-001` | `MOD-18` | Release candidate readiness evaluator | `SPEC-001-FR-018` | `SPEC-001-AC-MOD18-01` | `SPEC-033` | `v0.3.0` |
| `MOD-18-FEAT-002` | `MOD-18` | Configurable release gate policies & exceptions | `SPEC-001-FR-080` | `SPEC-001-AC-MOD18-02` | `SPEC-033`, `SPEC-045` | `v0.3.0` |
| `MOD-18-FEAT-003` | `MOD-18` | Blocker drill-down & readiness history | `SPEC-001-FR-081` | `SPEC-001-AC-MOD18-03` | `SPEC-033` | `v0.3.0` |
| `MOD-19-FEAT-001` | `MOD-19` | Version-specific Passport v1 JSON/PDF generator | `SPEC-001-FR-019` | `SPEC-001-AC-MOD19-01` | `SPEC-034` | `v0.3.0` |
| `MOD-19-FEAT-002` | `MOD-19` | Cryptographic signing & integrity verification v2 | `SPEC-001-FR-082` | `SPEC-001-AC-MOD19-02` | `SPEC-040` | `v0.5.0` |
| `MOD-19-FEAT-003` | `MOD-19` | Controlled sharing, expiration, revocation & log | `SPEC-001-FR-083` | `SPEC-001-AC-MOD19-03` | `SPEC-034`, `SPEC-040` | `v0.3.0` |
| `MOD-19-FEAT-004` | `MOD-19` | Passport revision comparison | `SPEC-001-FR-084` | `SPEC-001-AC-MOD19-04` | `SPEC-040` | `v0.5.0` |
| `MOD-20-FEAT-001` | `MOD-20` | Project-scoped Client Acceptance Workspace | `SPEC-001-FR-020` | `SPEC-001-AC-MOD20-01` | `SPEC-041` | `v0.5.0` |
| `MOD-20-FEAT-002` | `MOD-20` | Deliverable & evidence review with comments | `SPEC-001-FR-085` | `SPEC-001-AC-MOD20-02` | `SPEC-041` | `v0.5.0` |
| `MOD-20-FEAT-003` | `MOD-20` | Formal acceptance decision & history | `SPEC-001-FR-086` | `SPEC-001-AC-MOD20-03` | `SPEC-041` | `v0.5.0` |
| `MOD-20-FEAT-004` | `MOD-20` | Guest access expiration & revocation | `SPEC-001-FR-087` | `SPEC-001-AC-MOD20-04` | `SPEC-041` | `v0.5.0` |
| `MOD-21-FEAT-001` | `MOD-21` | Structured handover checklist | `SPEC-001-FR-021` | `SPEC-001-AC-MOD21-01` | `SPEC-042` | `v0.5.0` |
| `MOD-21-FEAT-002` | `MOD-21` | Documentation & inventory handover bundle | `SPEC-001-FR-088` | `SPEC-001-AC-MOD21-02` | `SPEC-042` | `v0.5.0` |
| `MOD-21-FEAT-003` | `MOD-21` | Ownership & responsibility sign-off record | `SPEC-001-FR-089` | `SPEC-001-AC-MOD21-03` | `SPEC-042` | `v0.5.0` |
| `MOD-21-FEAT-004` | `MOD-21` | Secret-rotation attestation reminder | `SPEC-001-FR-090` | `SPEC-001-AC-MOD21-04` | `SPEC-042` | `v0.5.0` |
| `MOD-22-FEAT-001` | `MOD-22` | Automated `axe-core` accessibility scanner | `SPEC-001-FR-022` | `SPEC-001-AC-MOD22-01` | `SPEC-043` | `v0.5.0` |
| `MOD-22-FEAT-002` | `MOD-22` | Responsive viewport & UX regression checks | `SPEC-001-FR-091` | `SPEC-001-AC-MOD22-02` | `SPEC-043` | `v0.5.0` |
| `MOD-22-FEAT-003` | `MOD-22` | Accessibility score & remediation guidance | `SPEC-001-FR-092` | `SPEC-001-AC-MOD22-03` | `SPEC-043` | `v0.5.0` |
| `MOD-23-FEAT-001` | `MOD-23` | Automated Lighthouse Core Web Vitals audit | `SPEC-001-FR-023` | `SPEC-001-AC-MOD23-01` | `SPEC-044` | `v0.5.0` |
| `MOD-23-FEAT-002` | `MOD-23` | Performance budget & regression gate | `SPEC-001-FR-093` | `SPEC-001-AC-MOD23-02` | `SPEC-044` | `v0.5.0` |
| `MOD-23-FEAT-003` | `MOD-23` | Controlled API latency benchmark | `SPEC-001-FR-094` | `SPEC-001-AC-MOD23-03` | `SPEC-044`, `SPEC-066` | `v0.5.0` |
| `MOD-23-FEAT-004` | `MOD-23` | Historical performance trend chart | `SPEC-001-FR-095` | `SPEC-001-AC-MOD23-04` | `SPEC-044` | `v0.5.0` |
| `MOD-24-FEAT-001` | `MOD-24` | Scheduled synthetic & availability monitor | `SPEC-001-FR-024` | `SPEC-001-AC-MOD24-01` | `SPEC-049` | `v0.6.0` |
| `MOD-24-FEAT-002` | `MOD-24` | Evidence expiration & dependency drift watcher | `SPEC-001-FR-096` | `SPEC-001-AC-MOD24-02` | `SPEC-049` | `v0.6.0` |
| `MOD-24-FEAT-003` | `MOD-24` | Monitoring alert routing | `SPEC-001-FR-097` | `SPEC-001-AC-MOD24-03` | `SPEC-049` | `v0.6.0` |
| `MOD-25-FEAT-001` | `MOD-25` | Infra & LLM cost estimator | `SPEC-001-FR-025` | `SPEC-001-AC-MOD25-01` | `SPEC-060` | `v0.9.0` |
| `MOD-25-FEAT-002` | `MOD-25` | Per-feature unit-cost & anomaly tracker | `SPEC-001-FR-098` | `SPEC-001-AC-MOD25-02` | `SPEC-060` | `v0.9.0` |
| `MOD-25-FEAT-003` | `MOD-25` | Cost optimization recommendations | `SPEC-001-FR-099` | `SPEC-001-AC-MOD25-03` | `SPEC-060` | `v0.9.0` |
| `MOD-26-FEAT-001` | `MOD-26` | Provider-independent ZDR AI Gateway | `SPEC-001-FR-026` | `SPEC-001-AC-MOD26-01` | `SPEC-020` | `v0.2.0` |
| `MOD-26-FEAT-002` | `MOD-26` | Model/provider provenance & ZDR policy ledger | `SPEC-001-FR-100` | `SPEC-001-AC-MOD26-02` | `SPEC-050` | `v0.7.0` |
| `MOD-26-FEAT-003` | `MOD-26` | Human approval & AI cost/quota governance | `SPEC-001-FR-101` | `SPEC-001-AC-MOD26-03` | `SPEC-050` | `v0.7.0` |
| `MOD-26-FEAT-004` | `MOD-26` | Endpoint privacy evidence attachment | `SPEC-001-FR-102` | `SPEC-001-AC-MOD26-04` | `SPEC-050` | `v0.7.0` |
| `MOD-27-FEAT-001` | `MOD-27` | Target AI app eval dataset & runner | `SPEC-001-FR-027` | `SPEC-001-AC-MOD27-01` | `SPEC-051` | `v0.7.0` |
| `MOD-27-FEAT-002` | `MOD-27` | Prompt regression & safety/injection suite | `SPEC-001-FR-103` | `SPEC-001-AC-MOD27-02` | `SPEC-051` | `v0.7.0` |
| `MOD-27-FEAT-003` | `MOD-27` | Eval score trend & Assurance Graph linking | `SPEC-001-FR-104` | `SPEC-001-AC-MOD27-03` | `SPEC-051` | `v0.7.0` |
| `MOD-28-FEAT-001` | `MOD-28` | PII & data-flow posture checks | `SPEC-001-FR-028` | `SPEC-001-AC-MOD28-01` | `SPEC-052` | `v0.7.0` |
| `MOD-28-FEAT-002` | `MOD-28` | Retention, export & deletion readiness checklist | `SPEC-001-FR-105` | `SPEC-001-AC-MOD28-02` | `SPEC-052` | `v0.7.0` |
| `MOD-28-FEAT-003` | `MOD-28` | International & DPDP applicability tracker | `SPEC-001-FR-106` | `SPEC-001-AC-MOD28-03` | `SPEC-052` | `v0.7.0` |
| `MOD-29-FEAT-001` | `MOD-29` | Control-to-evidence mapper (ASVS/GDPR) | `SPEC-001-FR-029` | `SPEC-001-AC-MOD29-01` | `SPEC-053` | `v0.7.0` |
| `MOD-29-FEAT-002` | `MOD-29` | SOC 2 & ISO 27001 evidence pack exporter | `SPEC-001-FR-107` | `SPEC-001-AC-MOD29-02` | `SPEC-061` | `v0.9.0` |
| `MOD-29-FEAT-003` | `MOD-29` | Control freshness & gap summary | `SPEC-001-FR-108` | `SPEC-001-AC-MOD29-03` | `SPEC-053` | `v0.7.0` |
| `MOD-30-FEAT-001` | `MOD-30` | Provider adapter framework & GitHub App | `SPEC-001-FR-030` | `SPEC-001-AC-MOD30-01` | `SPEC-015`, `SPEC-016` | `v0.1.0` |
| `MOD-30-FEAT-002` | `MOD-30` | CI/CD release gate webhook/action | `SPEC-001-FR-109` | `SPEC-001-AC-MOD30-02` | `SPEC-045` | `v0.5.0` |
| `MOD-30-FEAT-003` | `MOD-30` | Linear/Jira/Slack two-way sync | `SPEC-001-FR-110` | `SPEC-001-AC-MOD30-03` | `SPEC-054` | `v0.7.0` |
| `MOD-30-FEAT-004` | `MOD-30` | Integration health & token rotation status | `SPEC-001-FR-111` | `SPEC-001-AC-MOD30-04` | `SPEC-016`, `SPEC-054` | `v0.2.0` |
| `MOD-31-FEAT-001` | `MOD-31` | Project assurance summary & export | `SPEC-001-FR-031` | `SPEC-001-AC-MOD31-01` | `SPEC-024` | `v0.2.0` |
| `MOD-31-FEAT-002` | `MOD-31` | Cross-project executive trend dashboard | `SPEC-001-FR-112` | `SPEC-001-AC-MOD31-02` | `SPEC-055` | `v0.8.0` |
| `MOD-31-FEAT-003` | `MOD-31` | Scheduled report digest | `SPEC-001-FR-113` | `SPEC-001-AC-MOD31-03` | `SPEC-055` | `v0.8.0` |
| `MOD-32-FEAT-001` | `MOD-32` | In-app notification feed & read state | `SPEC-001-FR-032` | `SPEC-001-AC-MOD32-01` | `SPEC-015` | `v0.1.0` |
| `MOD-32-FEAT-002` | `MOD-32` | Email & webhook event dispatcher | `SPEC-001-FR-114` | `SPEC-001-AC-MOD32-02` | `SPEC-025` | `v0.2.0` |
| `MOD-32-FEAT-003` | `MOD-32` | Per-event notification preferences | `SPEC-001-FR-115` | `SPEC-001-AC-MOD32-03` | `SPEC-025` | `v0.2.0` |
| `MOD-33-FEAT-001` | `MOD-33` | 5-tier plan & subscription management | `SPEC-001-FR-033` | `SPEC-001-AC-MOD33-01` | `SPEC-056` | `v0.8.0` |
| `MOD-33-FEAT-002` | `MOD-33` | Usage metering, quotas & transparency dashboard | `SPEC-001-FR-116` | `SPEC-001-AC-MOD33-02` | `SPEC-057` | `v0.8.0` |
| `MOD-33-FEAT-003` | `MOD-33` | Upgrade/downgrade & quota-exhaustion handling | `SPEC-001-FR-117` | `SPEC-001-AC-MOD33-03` | `SPEC-056`, `SPEC-057` | `v0.8.0` |
| `MOD-34-FEAT-001` | `MOD-34` | Tenant health & migration status console | `SPEC-001-FR-034` | `SPEC-001-AC-MOD34-01` | `SPEC-058` | `v0.8.0` |
| `MOD-34-FEAT-002` | `MOD-34` | Worker queue, feature flag & abuse control panel | `SPEC-001-FR-118` | `SPEC-001-AC-MOD34-02` | `SPEC-058` | `v0.8.0` |
| `MOD-34-FEAT-003` | `MOD-34` | Audited break-glass support workflow | `SPEC-001-FR-119` | `SPEC-001-AC-MOD34-03` | `SPEC-058` | `v0.8.0` |
| `MOD-35-FEAT-001` | `MOD-35` | Server-side RBAC & enterprise audit | `SPEC-001-FR-035` | `SPEC-001-AC-MOD35-01` | `SPEC-009` | `v0.1.0` |
| `MOD-35-FEAT-002` | `MOD-35` | SAML/OIDC SSO & SCIM | `SPEC-001-FR-120` | `SPEC-001-AC-MOD35-02` | `SPEC-059` | `v0.8.0` |
| `MOD-35-FEAT-003` | `MOD-35` | Dedicated-DB, custom policy & data residency | `SPEC-001-FR-121` | `SPEC-001-AC-MOD35-03` | `SPEC-062`–`SPEC-064` | `v0.9.0` |
| `MOD-35-FEAT-004` | `MOD-35` | Enterprise SLA & retention policy overrides | `SPEC-001-FR-122` | `SPEC-001-AC-MOD35-04` | `SPEC-059`, `SPEC-064` | `v0.8.0` |
