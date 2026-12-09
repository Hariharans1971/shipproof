# Unified Findings, Remediation & Independent Verification Architecture

**Requirements:** `SPEC-002-AR-022` | **Modules:** `MOD-13`, `MOD-14`, `MOD-15`, `MOD-16`

- **Normalization & Deduplication:** All assessment sources (`MOD-06`–`12`, `22`, `23`, `27`) emit findings normalized by `(component_id, rule_or_check_key, file_or_route_location)` into `tenant_<id>.findings` with preserved provenance links and redacted secret snippets (`BR-008`).
- **Status Lifecycle:** `Open` → `In Triage` → `Remediation Proposed` (`MOD-14`/`15`) → `Pending Verification` → `Verified Fixed` (only via `MOD-16` on a newer SHA, `BR-015`) or `Accepted Exception` (requires approver, rationale, and expiry; auto-reopens on expiry) or `False Positive` (audited).
- **Strict Proposer/Validator Separation:**
  - `ai_guidance` (`MOD-14`) and `fix_sandbox` (`MOD-15`) stage candidate patches in isolated containers without touching the default branch.
  - Only `independent_verification` (`MOD-16`) can run targeted retests/regressions and transition a finding to `Verified Fixed`.
  - PR draft export (`MOD-15-FEAT-004`) is blocked (`409`) unless `MOD-16` passes **and** explicit human approval is recorded (`BR-017`).
