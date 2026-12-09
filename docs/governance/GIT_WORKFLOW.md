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

## 3. Recommended GitHub Branch Protection & Rulesets

*(Documented for human repository administrators; never modified automatically by agents.)*
- **`main` & `develop`:** Require pull request before merging, require ≥ 1 human approval, dismiss stale reviews on new commits, require status checks (`ruff`, `mypy`, `pytest`, `pnpm lint`, `pnpm typecheck`, `vitest`, `governance-verify`) to pass, block force pushes, block branch deletion, and restrict direct pushes.
