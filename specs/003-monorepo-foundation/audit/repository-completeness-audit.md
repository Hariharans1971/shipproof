# SPEC-003 Phase C: Repository Completeness Audit (`FIND-003-05`)

## 1. Findings
- `scripts/verify_repo_completeness.py` previously included `GOV_REQUIRED_FILES + ADR_REQUIRED + SPEC_001_REQUIRED + SPEC_002_REQUIRED` (`114` docs) but did **not** include `SPEC-003` deliverables in the required inventory.
- Adding `SPEC-003` unconditionally to `get_required_inventory()` would break `--mode committed --ref HEAD` on `f700812` (before `SPEC-003` is committed) and on historical refs (`e9936ec`, `fe0206b`).

## 2. Ref-Aware / Version-Aware Inventory Solution
- **`get_required_inventory(present_paths=None)`:**
  - Base inventory (`114` docs): `GOV_REQUIRED_FILES + ADR_REQUIRED + SPEC_001_REQUIRED + SPEC_002_REQUIRED`.
  - `SPEC-003` inventory (`29` core/contract/arch/testing/traceability/audit/checklist deliverables): included when validating `working`, `staged`, or a `committed` tree where `specs/003-monorepo-foundation/` is present in that ref!
  - Preserves missing-document detection across `working`, `staged`, and `committed` modes, preserves `.gitignore` runtime exclusions, and prevents false failures when validating an older historical ref (`f700812`) while `SPEC-003` exists locally.
- **Expanded Fixtures (`scripts/test_repo_completeness.py`):** Preserves all `10` existing fixtures and adds `6` new `SPEC-003` / ref-aware fixtures (`test_11`–`test_16`).
