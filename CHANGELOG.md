# Changelog

All notable changes to ShipProof will be documented in this file following [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Governance & Recovery (`INC-001` — `docs/governance-recovery-closure`)
- Closed branch governance incident [`INC-001`](./docs/governance/incidents/INC-001-branch-governance-recovery.md): accidental PR #2 merge into `main` (`2348be8`) was non-destructively reverted via PR #4 (`889fdbd`, restoring `main` tree to `2d71f1e`), GitHub default branch set to `develop` (`origin/HEAD` → `refs/remotes/origin/develop`), and owner-reported rulesets (`shipproof-main-protection`, `shipproof-develop-protection`) + pre-`main` release ancestry checks documented. (`v0.1.0` remains unreleased.)

### Merged (`SPEC-001` — `e9936ec`, PR #3 into `develop`, Human Approved `38225a8`)
- Formalized `specs/001-product-specification/*` covering all 35 product modules (`MOD-01`–`MOD-35`), 122 features, 122 feature-level FRs (`SPEC-001-FR-001`–`122`), 145 acceptance criteria (`122` feature + `23` core/cross-cutting), 16 NFRs, 35 business rules, 63 competitors, 17 personas (B2C & B2B), 13 public + 22 authenticated app page categories, 5-tier provider-independent commercial model, Assurance Graph, Evidence Passport, and end-to-end traceability.
- Completed Phase C independent audit (`specs/001-product-specification/audit/*`), reconciled `docs/product/*` and `BRANCH_PLAN.md`, upgraded `scripts/verify_spec_001.py`, and added controlled negative-fixture tests in `scripts/test_validators.py`.
- Human approval recorded (`2026-12-09`): `SPEC-001` set to `Verified and Approved for Merge` into `develop` (not yet merged into `develop`; `v0.1.0` remains unreleased) and `FIND-012` accepted as a documented low-severity research limitation.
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
