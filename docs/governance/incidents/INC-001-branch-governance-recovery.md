# INC-001: Accidental PR #2 Merge into `main` & Branch Governance Recovery

- **Incident ID:** `INC-001`
- **Date:** `2026-12-09`
- **Severity:** High (Branch Governance)
- **Status:** **Recovered & Closed (No Production Release Occurred; `v0.1.0` Unreleased)**
- **Closure Branch:** `docs/governance-recovery-closure`

---

## 1. Incident Description

GitHub Pull Request #2 (`docs/001-product-specification`) was accidentally squash-merged into `main` as commit `2348be8` instead of `develop`. `main` is reserved exclusively for tagged production releases (`v0.1.0`+), whereas `develop` is the integration branch for verified specifications.

## 2. Root Cause

1. GitHub's default base branch was not yet set to `develop` (or the PR target defaulted to `main` during PR #2 creation).
2. Repository branch rulesets (`shipproof-main-protection`, `shipproof-develop-protection`) and automated CI release-source branch validation (`SPEC-005`) were not yet active at the time of PR #2.

## 3. Impact

- `main` temporarily contained `SPEC-001` documentation commits ahead of `v0.1.0` release readiness.
- No application runtime code, database, or production environment existed or was deployed.
- `v0.1.0` remained unreleased, and `develop` remained intact without history rewriting or force-pushing.

## 4. Verified Git Commit Evidence

| Event | Commit / Ref | Local Git Verification |
| :--- | :--- | :--- |
| Initial repository | `2d71f1e` | Verified baseline tree for `main` |
| Product research integration | `93d7e16` | Verified in `develop` history |
| `SPEC-000` integration | `fe0206b` | Verified in `develop` history |
| Accidental PR #2 merge into `main` | `2348be8` | Verified in `main` history |
| `SPEC-001` human approval commit | `38225a8` | Verified on `origin/docs/001-product-specification` |
| Correct `SPEC-001` PR #3 merge into `develop` | `e9936ec` | Verified `origin/develop` HEAD |
| Recovery PR #4 merge into `main` (revert) | `889fdbd` | Verified `origin/main` HEAD; `git diff --stat 2d71f1e origin/main` = `0` diffs |
| GitHub default branch / `origin/HEAD` | `develop` / `refs/remotes/origin/develop` | Verified via `git symbolic-ref refs/remotes/origin/HEAD` |

## 5. Recovery Timeline

1. **Incident Detected:** Accidental merge of PR #2 into `main` (`2348be8`) identified during `SPEC-001` Phase D finalization.
2. **Human Approval Recorded:** `SPEC-001` human approval and `FIND-012` acceptance recorded at `38225a8`.
3. **Corrective Merge to `develop`:** `SPEC-001` merged cleanly into `develop` via PR #3 (`e9936ec`).
4. **`main` Restored Non-Destructively:** `main` restored to match `2d71f1e` via revert PR #4 (`889fdbd`), with zero history rewriting and zero force-pushes.
5. **Default Branch & Rulesets:** GitHub default branch set to `develop`; owner created `shipproof-main-protection` and `shipproof-develop-protection`.

## 6. Corrective & Preventive Controls

- **Immediate Corrective Actions:** Restored `main` via revert PR #4 (`889fdbd`), merged `SPEC-001` into `develop` via PR #3 (`e9936ec`), and switched default branch to `develop`.
- **Owner-Reported Branch Rulesets:** `shipproof-main-protection` and `shipproof-develop-protection` (each reported active with 3 rules targeting 1 branch; intended config: restrict branch deletion, block force pushes, require PRs before merging, require conversation resolution, 0 mandatory external approvals initially).
- **Planned Automated Controls (`SPEC-005`):** Required CI status checks (`verify_governance.py`, `verify_spec_001.py`, `test_validators.py`, lint, typecheck, test suites) and release-source branch validation will be introduced in `SPEC-005`.

## 7. Remaining Verification Limitations

- Individual rules, exact target patterns, bypass permissions, and enforcement behavior of `shipproof-main-protection` and `shipproof-develop-protection` are **owner-reported** and have **not** been independently verified via GitHub API/UI from this local environment.

## 8. Future Release Integration Considerations

- The accidental squash merge (`2348be8`) and its revert (`889fdbd`) remain in `main`'s immutable Git history.
- **Mandatory Pre-Release Gate (before first legitimate release into `main`):**
  1. Perform a full release-tree comparison (`git diff` between release candidate and `main`).
  2. Review Git ancestry and merge behavior (ensuring the revert `889fdbd` does not cause unintended file omissions on merge).
  3. Verify all intended release files are present and not omitted.
  4. Complete all release acceptance checks.
  5. Obtain explicit human authorization before merging or tagging `v0.1.0`+.
