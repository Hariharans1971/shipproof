# CI/CD & Quality Architecture

**Requirements:** `SPEC-002-AR-024`, `SPEC-002-AR-025` | **Mapping:** `SPEC-003`, `SPEC-004`, `SPEC-005`

## 1. Automated CI Quality Gates (`SPEC-005`)

- **Formatting & Linting:** `ruff format --check`, `ruff check`, `eslint`, `prettier --check`.
- **Static Typing:** `mypy` (strict Python), `tsc --noEmit` (TypeScript), `import-linter` (zero circular domain imports).
- **File-Length & Governance:** `verify_governance.py` (`<= 999` lines/file, `0` broken links, `0` secret hits), `verify_spec_001.py`, `verify_spec_002.py`, `test_validators.py`.
- **Test Suites:** `pytest` (unit, integration, migration, tenant isolation, RBAC, AI mocks), `vitest` (RTL components), `playwright` + `axe-core` (E2E & WCAG AA).
- **Supply Chain & Security:** `pip-audit`, `pnpm audit`, license-policy check (`LICENSE_REGISTER.md` — no AGPL/SSPL), secret scanning, and production `next build`.

## 2. `INC-001` Pre-`main` Release Governance Gate

Preserving `INC-001` lessons (`docs/governance/incidents/INC-001-branch-governance-recovery.md`), CI/release workflows must enforce:
1. Release-source branch validation (only `release/*` or approved `hotfix/*` may target `main`).
2. Full release-tree comparison (`git diff` vs. `main`) and file-omission checks before any legitimate `main` merge (`v0.1.0`+), ensuring historical revert `889fdbd` does not omit intended files.
3. Explicit human approval before merging or tagging. *(No GitHub settings are modified in Phase B.)*
