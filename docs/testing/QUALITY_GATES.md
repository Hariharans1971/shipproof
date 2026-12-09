# ShipProof — CI/CD & Engineering Quality Gates

**Version:** 0.0.1 (Stage 01)  
**Last Updated:** 2026-12-09

---

## 1. Pull Request Quality Gates (GitHub Actions)

Every PR targeting `develop` or `main` must pass all automated checks before merge:

| Gate | Tool / Check | Failure Condition |
| :--- | :--- | :--- |
| **Conventional Commit / PR Title** | Commitlint / PR check | Non-conforming commit or PR title. |
| **File Size Ceiling** | Custom `scripts/check_file_sizes.py` | Any manually maintained source file ≥ 1,000 lines. |
| **Python Lint & Format** | `ruff check` & `ruff format --check` | Any lint violation or unformatted file. |
| **Python Type Check** | `mypy` (strict mode on core domains) | Any type error. |
| **Python Tests & Isolation** | `pytest` | Any unit, integration, migration, or cross-tenant isolation failure. |
| **Frontend Lint & Types** | `pnpm lint` & `pnpm typecheck` | Any ESLint or `tsc` error. |
| **Frontend Unit Tests** | `pnpm test` (Vitest) | Any failing test. |
| **Dependency Security** | `pip-audit` & `pnpm audit` | Unmitigated High/Critical CVEs. |
| **Docs Link Check** | `scripts/check_links.py` (or markdown link check) | Broken internal doc links. |

---

## 2. Release & Merge Rules

- **No Direct Commits to `main` or `develop`:** All work flows via `feat/*`, `fix/*`, `docs/*`, etc., through PRs.
- **Human Approval Required:** Production releases (`release/*` → `main` + tag) and sensitive security/infrastructure changes require explicit human approval.
