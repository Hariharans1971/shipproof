# SPEC-005: Branch Protection & Ruleset Plan

**Governing Incident:** [`INC-001`](../../docs/governance/incidents/INC-001-branch-governance-recovery.md)
**Important:** Do not modify GitHub rulesets automatically. Add required status checks **only after** `.github/workflows/ci.yml` executes green on GitHub and exact check names are confirmed.

---

## 1. Recommended Rulesets

| Ruleset | Target | Required Settings | Required Status Checks (After First Green Run) |
| :--- | :--- | :--- | :--- |
| **`shipproof-develop-protection`** | `develop` | Block deletion, block force-push, require PR before merge, require conversation resolution, require linear/clean PR checks | `ci-gate`, `governance`, `quality-and-tests`, `contracts-parity`, `infra-smoke`, `security` |
| **`shipproof-main-protection`** | `main` | All `develop` rules + `release/*` or `hotfix/*` source validation + `INC-001` tree/ancestry check + explicit PO approval | All `develop` checks + `release-source-gate` |

---

## 2. `INC-001` Pre-`main` Release Checklist (Product Owner)
1. Confirm PR source branch is `release/*` or `hotfix/*` (never `feat/*`, `chore/*`, or `docs/*`).
2. Run full tree comparison (`git diff <release-candidate> main`) to confirm revert `889fdbd` does not omit intended files.
3. Verify `verify_repo_completeness.py --mode committed --ref HEAD` passes with all required docs present.
4. Confirm explicit human authorization before merging or tagging `v0.1.0`+.
