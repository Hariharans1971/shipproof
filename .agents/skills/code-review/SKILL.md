---
name: code-review
description: Review PRs and code changes for correctness, modularity, file-size compliance, security, and test coverage.
---

# Code Review

## 1. Purpose
Ensure all pull requests meet ShipProof's engineering constitution, modularity, security, and test standards before merge.

## 2. Inputs
- PR diff, `.github/PULL_REQUEST_TEMPLATE.md`, active `SPEC-XXX`, CI check results.

## 3. Prerequisites
- Active `SPEC-XXX` approved; CI quality gates executed.

## 4. Applicable Specifications
- `SPEC-000` through `SPEC-069`

## 5. Workflow
1. Verify PR stays within `SPEC-XXX` scope and references `SPEC-XXX-FR/AC` IDs.
2. Check 999-line ceiling, domain separation, no circular imports, and no duplicated logic.
3. Verify RBAC, tenant isolation, untrusted input handling, and test coverage.

## 6. Restrictions
- Never approve PRs with failing CI gates, unverified claims, or missing isolation tests.

## 7. Expected Outputs
- Actionable review comments or explicit merge approval recommendation.

## 8. Verification Requirements
- All `QUALITY_GATES.md` checks verified passing.

## 9. Failure Handling
- Request changes and mark PR `Blocked` until all constitution/quality violations are fixed.
