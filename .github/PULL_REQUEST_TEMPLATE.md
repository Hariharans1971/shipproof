## Specification ID
- **SPEC-ID:** `SPEC-XXX`
- **Target Version:** `vX.Y.Z`

## Summary
<!-- Concise summary of changes and why this PR exists. -->

## Requirements Implemented
<!-- List traceable IDs, e.g., SPEC-XXX-FR-001, SPEC-XXX-NFR-001 -->

## Changed Modules
<!-- List affected domains/apps/packages/docs -->

## Acceptance Criteria
<!-- List SPEC-XXX-AC-NNN and verification status -->

## Test Results
<!-- Record exact commands run, exit codes, and passed/failed/skipped counts -->

## Security and Privacy Impact
<!-- Confirm tenant isolation, RBAC, private S3, ZDR AI, and untrusted-input boundaries -->

## Migration Impact
<!-- Confirm Alembic platform/tenant migrations or "None" -->

## Dependency and License Impact
<!-- Confirm lockfile updates, pip-audit/pnpm audit, and LICENSE_REGISTER.md compliance -->

## Documentation Updates
<!-- List updated specs, ADRs, PROJECT_STATUS.md, CHANGELOG.md -->

## Known Limitations
<!-- Explicitly list any skipped tests, unverified items, or open questions -->

## Rollback Considerations
<!-- Describe safe rollback steps if issues arise -->

## Reviewer Checklist
- [ ] Changes stay strictly within approved `SPEC-XXX` scope.
- [ ] All manually maintained source files are ≤ 999 lines.
- [ ] Cross-tenant isolation and RBAC checks verified (if applicable).
- [ ] No credentials, secrets, or unapproved external scripts added.
- [ ] Internal links and formatting checks pass (`git diff --check`).
