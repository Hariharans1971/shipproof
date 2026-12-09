---
name: production-readiness
description: Verify staging, backup/recovery, observability, rollback plans, and release gates prior to production deployment.
---

# Production Readiness

## 1. Purpose
Ensure releases (`v0.3.0`, `v0.5.0`, `v1.0.0`) meet operational, security, backup, observability, and human-approval gates.

## 2. Inputs
- Release candidate branch (`release/X.Y.Z`), `verification.md`, runbooks, CI results.

## 3. Prerequisites
- All milestone specs `Verified` and `Reviewed`.

## 4. Applicable Specifications
- `SPEC-035`, `SPEC-046`, `SPEC-065`, `SPEC-068`, `SPEC-069`

## 5. Workflow
1. Confirm all CI gates, cross-tenant isolation tests, and `pip-audit`/`pnpm audit` pass.
2. Verify OpenTelemetry, structured logging, and backup/restore drills.
3. Verify rollback procedure and operational runbooks.
4. Request explicit human Deployment Approval.

## 6. Restrictions
- Never deploy to production or merge `release/*` without explicit human approval.

## 7. Expected Outputs
- Production readiness sign-off dossier and updated `CHANGELOG.md`.

## 8. Verification Requirements
- Full regression suite + restore drill evidence + human sign-off.

## 9. Failure Handling
- Mark release `Blocked` and document failing gates or missing runbooks.
