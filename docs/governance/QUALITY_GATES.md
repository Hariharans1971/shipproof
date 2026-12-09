# ShipProof — Quality Gates

**Governing Constitution:** [`.specify/memory/constitution.md`](../../.specify/memory/constitution.md)  
**Detailed Testing Strategy:** [`TEST_STRATEGY.md`](../testing/TEST_STRATEGY.md)  
**Last Updated:** 2026-12-09

---

## 1. Mandatory Verification Gates

Every specification and pull request must pass applicable automated and manual gates before merge:

| Gate Category | Tools / Checks | Requirement |
| :--- | :--- | :--- |
| **Governance & Docs** | Link checker, 999-line ceiling check, spec ID/branch uniqueness, secret-pattern scan | 0 broken links, 0 oversized manual files, 0 secret pattern hits. |
| **Repository Completeness** | `python scripts/verify_repo_completeness.py --mode <working\|staged\|committed>` | `working`: 0 ignored docs & all required files on disk (allows untracked drafts); `staged`: pre-commit gate verifying all required & local docs are staged; `committed` (`--ref HEAD`): CI/PR gate verifying the committed Git tree directly. |
| **Python Quality** | `ruff check`, `ruff format --check`, `mypy` | 0 lint/format/type errors. |
| **Python Tests** | `pytest` (unit, integration, migration, **cross-tenant isolation**) | 100% pass; deterministic AI mocks in CI; explicit reporting of any skipped tests. |
| **Frontend Quality** | `pnpm lint`, `pnpm typecheck` (`tsc --noEmit`) | 0 ESLint or TypeScript errors. |
| **Frontend & E2E Tests** | `vitest`, `playwright` (with `axe-core` accessibility checks) | 100% pass on affected suites. |
| **Security & Supply Chain** | `pip-audit`, `pnpm audit`, license register check | 0 unmitigated High/Critical CVEs or prohibited licenses. |

---

## 2. Honest Reporting Rule

- Never report unexecuted checks as passed.
- Always distinguish **passed**, **failed**, **skipped**, **inconclusive**, and **untested** requirements.
