# ShipProof — Git Workflow & Branch Protection

**Governing Constitution:** [`.specify/memory/constitution.md`](../../.specify/memory/constitution.md)  
**Branch Register:** [`BRANCH_PLAN.md`](../releases/BRANCH_PLAN.md)  
**Last Updated:** 2026-12-09

---

## 1. Branch Model

- **`main`**: Stable, tagged production releases only (`v0.1.0`, `v0.2.0`, ...). No direct commits or feature development.
- **`develop`**: Integration branch for verified, PR-reviewed specifications.
- **Working Branches (1 branch per specification, created only when work begins):**
  - `chore/*` (governance, scaffolding, infra, CI)
  - `docs/*` (research, specifications, architecture)
  - `feat/*` (product modules & capabilities)
  - `fix/*`, `refactor/*`, `test/*`, `release/*`, `hotfix/*`

---

## 2. Commit & PR Rules

1. **Conventional Commits (`1.0.0`):** `feat:`, `fix:`, `docs:`, `chore:`, `test:`, `refactor:`, `perf:`, `ci:`.
2. **Semantic Versioning (`2.0.0`):** `MAJOR.MINOR.PATCH` (`0.x.y` during pre-1.0 development).
3. **Pull Requests:** Every PR must use [`.github/PULL_REQUEST_TEMPLATE.md`](../../.github/PULL_REQUEST_TEMPLATE.md), reference its `SPEC-XXX` ID, pass required CI checks, and receive human review.
4. **Prohibited Actions:** No force-push, no destructive history rewriting (`reset --hard`, `rebase` on shared branches), no switching branches with a dirty working tree, and no merge/push/deploy without explicit human approval.

---

## 3. GitHub Branch Protection, Rulesets & Incident History

### Owner-Reported Rulesets (`2026-12-09`)
*(Reported active by repository owner; individual rules, exact target patterns, bypass permissions, and enforcement behavior have **not** been independently verified via GitHub API/UI from this local environment.)*
- **`shipproof-main-protection`** & **`shipproof-develop-protection`**: Each displays 3 branch rules targeting 1 branch with intended configuration: restrict branch deletion, block force pushes, require pull requests before merging, require conversation resolution, and 0 mandatory external approvals initially.
- **Planned CI Enforcement (`SPEC-005`):** Required CI status checks (`ruff`, `mypy`, `pytest`, `pnpm lint`, `pnpm typecheck`, `vitest`, `verify_governance.py`, `verify_spec_001.py`) and release-source branch validation will be introduced during `SPEC-005`.

### Future Release Integration Safety (`INC-001`)
- Accidental PR #2 squash merge (`2348be8`) and revert PR #4 (`889fdbd`) remain in `main`'s immutable history (see [`INC-001`](./incidents/INC-001-branch-governance-recovery.md)).
- Before the first legitimate release into `main`, require: full release-tree comparison, review of Git ancestry and merge behavior, verification that intended release files are not omitted, complete release acceptance checks, and explicit human authorization.
