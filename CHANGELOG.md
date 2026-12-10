# Changelog

All notable changes to ShipProof will be documented in this file following [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and [Semantic Versioning](https://semver.org/).

## [Unreleased]

### In Progress (`SPEC-005` — `chore/005-ci-quality-gates`, Phases D–F Local Verification Complete)
- Implemented `.github/workflows/ci.yml` (SHA-pinned actions, `governance`, `quality-and-tests`, `contracts-parity`, `infra-smoke`, `security`, `windows-compat`, `release-source-gate`, `ci-gate`), `.github/dependabot.yml`, manual-only `.coderabbit.yaml`, `scripts/verify_ci_gate.py`, `scripts/verify_release_source.py`, `scripts/verify_spec_005.py`, `scripts/test_spec_005_validators.py`, and registry digest-pinned `compose.yaml` (`8/9` tasks complete; hosted GitHub CI run pending Phase G push).

### Merged (`SPEC-004` — `0acd6e4`, PR #8 into `develop`, feature commit `a212d3d`)
- Completed and merged `SPEC-004` Local Docker Infrastructure (`compose.yaml` for `postgres:17-alpine` on `127.0.0.1:15432->5432`, `valkey/valkey:8-alpine` on `127.0.0.1:6379`, `chrislusf/seaweedfs:4.57` on `127.0.0.1:8333` with `s3config.json`), `verify_infra_smoke.py`, `verify_linux_repro.sh` (`node:24-slim` + `uv:python3.13-bookworm-slim`), `verify_spec_004.py`, `BOUNDED_ITERATION_WORKFLOW.md`, and `AI_TOOLING_EVALUATION.md` (`7/7` tasks, `7/7` ACs; Windows vs. Linux patch differences and Python-only `13` vs. `14` Pytest scope preserved for `SPEC-005`).

### Merged (`SPEC-003` — `4886b31`, PR #7 into `develop`)
- Completed and merged `SPEC-003` Monorepo Foundation (`apps/web`, `apps/api`, `apps/worker`, `packages/{contracts,api-client,ui,config-typescript,config-eslint}`), `setuptools 84.2.1` + `eslint 9.39.5` + `uv`-managed `Python 3.13.15`, `pnpm-lock.yaml` & `uv.lock`, `33/33` tasks and `20/20` ACs (`v0.1.0` remains unreleased; human-supplied browser recovery recorded, noting exact `Retry Connection` click interaction was not separately confirmed).

### Merged (`SPEC-002` — `f700812`, PR #6 into `develop`, Product Owner Ratified `2026-12-09`)
- Completed `SPEC-002` System Architecture (Phases A, A.1, B, C, C.1, and D): `28` architecture specs (`23` Mermaid diagrams), `25` `SPEC-002-AR-*`, `20` `SPEC-002-AC-*`, `122/122` FR & `16/16` NFR traceability, `67/67` downstream `SPEC-003`–`069` mappings, `16` risks (`ARCH-RISK-001`–`016`), `scripts/verify_spec_002.py`, and controlled fixture tests.
- Recorded explicit Product Owner ratification (`2026-12-09`) for `DEC-01`–`DEC-14`: `ADR-003` & `ADR-004` `Accepted`; `ADR-001` & `ADR-002` `Accepted (Conditional)`; `ADR-005` `Accepted (Conditional — Production Provider Deferred)`, and merged into `develop` at `f700812` (PR #6; `v0.1.0` remains unreleased).

### Governance & Recovery (`INC-001` — `docs/governance-recovery-closure`)
- Closed branch governance incident [`INC-001`](./docs/governance/incidents/INC-001-branch-governance-recovery.md): accidental PR #2 merge into `main` (`2348be8`) was non-destructively reverted via PR #4 (`889fdbd`, restoring `main` tree to `2d71f1e`), GitHub default branch set to `develop` (`origin/HEAD` → `refs/remotes/origin/develop`), and owner-reported rulesets (`shipproof-main-protection`, `shipproof-develop-protection`) + pre-`main` release ancestry checks documented. (`v0.1.0` remains unreleased.)

### Merged (`SPEC-001` — `e9936ec`, PR #3 into `develop`, Human Approved `38225a8`)
- Formalized `specs/001-product-specification/*` covering all 35 product modules (`MOD-01`–`MOD-35`), 122 features, 122 feature-level FRs (`SPEC-001-FR-001`–`122`), 145 acceptance criteria (`122` feature + `23` core/cross-cutting), 16 NFRs, 35 business rules, 63 competitors, 17 personas (B2C & B2B), 13 public + 22 authenticated app page categories, 5-tier provider-independent commercial model, Assurance Graph, Evidence Passport, and end-to-end traceability.
- Completed Phase C independent audit (`specs/001-product-specification/audit/*`), reconciled `docs/product/*` and `BRANCH_PLAN.md`, upgraded `scripts/verify_spec_001.py`, and added controlled negative-fixture tests in `scripts/test_validators.py`.
- Human approval recorded (`2026-12-09`, `38225a8`): `SPEC-001` approved and `FIND-012` accepted as a documented low-severity research limitation, then merged into `develop` at `e9936ec` (PR #3; `v0.1.0` remains unreleased).
- Branch governance incident recorded (`2026-12-09`): GitHub PR #2 was accidentally merged into `main` (`2348be8`) instead of `develop`.
- Resolved Spec Kit 6-file CRLF/LF manifest warning via `.gitattributes` override (`.specify/scripts/powershell/*.ps1 text eol=lf`).

### Merged (`SPEC-000` — `fe0206b`, PR #1 into `develop`)
- Integrated `github/spec-kit` (`v1.4.9`, MIT) with the official Antigravity (`agy`) integration into `.specify/` and `.agents/skills/speckit-*`, and ratified `.specify/memory/constitution.md` (`v1.0.0`, `2026-12-09`, 28 engineering principles). (`v0.1.0` not yet released.)
- Created `specs/000-project-constitution/*` (7 specification artifacts) and `docs/governance/*` (9 governance standards).
- Created `docs/research/SPEC_FRAMEWORK_COMPARISON.md` and `docs/releases/SPECIFICATION_REGISTER.md` (`SPEC-000`–`SPEC-069`, 35 product modules, 16 engineering deliverables).
- Standardized 14 existing skills and added 6 governance skills (20 custom ShipProof skills + 9 official Spec Kit `agy` skills) in `.agents/skills/`.
- Added `.github/ISSUE_TEMPLATE/*`, `.github/PULL_REQUEST_TEMPLATE.md`, `.editorconfig`, `.gitattributes`, and `.gitignore`.
- Reconciled `AGENTS.md`, `README.md`, `PROJECT_STATUS.md`, `CONTRIBUTING.md`, `SECURITY.md`, `FEATURE_CATALOG.md`, `PRODUCT_ROADMAP.md`, `VERSION_ROADMAP.md`, and `BRANCH_PLAN.md`.

## [0.0.1] - 2026-12-09 (Stage 01 Merged: `93d7e16`)
- Completed Stage 01 product research (`d4db89c`): 51 competitors, 20 OSS references, 5 proposed ADRs, architecture/security/testing docs, and initial agent governance.
