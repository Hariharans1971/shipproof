# ShipProof â€” Git Governance & Branch Plan

**Version:** 0.0.1 (`SPEC-000` Reconciled)
**Last Updated:** 2026-12-09
**Full 70-Branch Mapping:** [`SPECIFICATION_REGISTER.md`](./SPECIFICATION_REGISTER.md)

---

## 1. Branching Model

- **`main`**: Stable, tagged production releases only. Restored to `2d71f1e` file contents via revert PR #4 (`889fdbd`) after `INC-001`; `v0.1.0` unreleased.
- **`develop`**: Integration branch & GitHub default branch (`origin/HEAD` → `refs/remotes/origin/develop`); holds merged Stage 01 (`93d7e16`), `SPEC-000` (`fe0206b`, PR #1), and `SPEC-001` (`e9936ec`, PR #3).
- **`docs/001-product-research`**: Completed historical Stage 01 branch (preserved, never rewritten).
- **One working branch per specification** (`chore/*`, `docs/*`, `feat/*`, `fix/*`, `refactor/*`, `test/*`, `release/*`, `hotfix/*`), created **only** when work on that specification begins.

---

## 2. Canonical Immediate Branches (`SPEC-000` â€“ `SPEC-010`)

1. `chore/000-project-constitution` (`SPEC-000`, `Merged` into `develop` at `fe0206b`, PR #1)
2. `docs/001-product-specification` (`SPEC-001`, `Merged` into `develop` at `e9936ec`, PR #3; human approved at `38225a8`)
3. `docs/governance-recovery-closure` (`INC-001` governance recovery closure, `Merged` into `develop` at `7af7478`)
4. `docs/002-system-architecture` (`SPEC-002`, `Merged` into `develop` at `f700812`, PR #6; ratified `2026-12-09`)
5. `chore/003-monorepo-foundation` (`SPEC-003`, `Merged` into `develop` at `4886b31`, PR #7)
6. `chore/004-local-infrastructure` (`SPEC-004`, `Merged` into `develop` at `0acd6e4`, PR #8; feature commit `a212d3d`)
7. `chore/005-ci-quality-gates` (`SPEC-005`, active)
8. `feat/006-database-foundation` (`SPEC-006`)
9. `feat/007-tenant-isolation` (`SPEC-007`)
10. `feat/008-authentication` (`SPEC-008`)
11. `feat/009-rbac` (`SPEC-009`)
12. `feat/010-object-storage` (`SPEC-010`)

> **Incident Closure (`INC-001`):** Accidental PR #2 merge into `main` (`2348be8`) was non-destructively reverted via PR #4 (`889fdbd`, matching `2d71f1e` tree), and `SPEC-001` merged cleanly into `develop` via PR #3 (`e9936ec`). See [`INC-001`](../governance/incidents/INC-001-branch-governance-recovery.md) for pre-release ancestry checks required before the first legitimate `main` release.

For the complete `SPEC-000` through `SPEC-069` branch mapping, see [`SPECIFICATION_REGISTER.md`](./SPECIFICATION_REGISTER.md).
