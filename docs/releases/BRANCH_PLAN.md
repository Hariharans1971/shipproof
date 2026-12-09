# ShipProof â€” Git Governance & Branch Plan

**Version:** 0.0.1 (`SPEC-000` Reconciled)
**Last Updated:** 2026-12-09
**Full 70-Branch Mapping:** [`SPECIFICATION_REGISTER.md`](./SPECIFICATION_REGISTER.md)

---

## 1. Branching Model

- **`main`**: Production-ready tagged releases only.
- **`develop`**: Integration branch (`93d7e16` currently holds merged Stage 01 research `d4db89c`).
- **`docs/001-product-research`**: Completed historical Stage 01 branch (preserved, never rewritten).
- **One working branch per specification** (`chore/*`, `docs/*`, `feat/*`, `fix/*`, `refactor/*`, `test/*`, `release/*`, `hotfix/*`), created **only** when work on that specification begins.

---

## 2. Canonical Immediate Branches (`SPEC-000` â€“ `SPEC-010`)

1. `chore/000-project-constitution` (`SPEC-000`, `Merged` at `fe0206b`, PR #1)
2. `docs/001-product-specification` (`SPEC-001`, active)
3. `docs/002-system-architecture` (`SPEC-002`)
4. `chore/003-monorepo-foundation` (`SPEC-003`)
5. `chore/004-local-infrastructure` (`SPEC-004`)
6. `chore/005-ci-quality-gates` (`SPEC-005`)
7. `feat/006-database-foundation` (`SPEC-006`)
8. `feat/007-tenant-isolation` (`SPEC-007`)
9. `feat/008-authentication` (`SPEC-008`)
10. `feat/009-rbac` (`SPEC-009`)
11. `feat/010-object-storage` (`SPEC-010`)

For the complete `SPEC-000` through `SPEC-069` branch mapping, see [`SPECIFICATION_REGISTER.md`](./SPECIFICATION_REGISTER.md).
