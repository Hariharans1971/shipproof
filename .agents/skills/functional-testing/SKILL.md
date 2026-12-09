---
name: functional-testing
description: Author and run Vitest, Pytest, and Playwright E2E/API functional tests for ShipProof and target QA packs.
---

# Functional Testing

## 1. Purpose
Verify functional correctness across ShipProof's own codebase and customer target applications via isolated Playwright/API suites.

## 2. Inputs
- Acceptance criteria (`SPEC-XXX-AC-NNN`), user journeys, approved staging target URLs.

## 3. Prerequisites
- `SPEC-005` (CI), `SPEC-015` (Workers), and target ownership attestation (for customer QA).

## 4. Applicable Specifications
- `SPEC-029`, `SPEC-033`, `SPEC-037`, `SPEC-039`, `SPEC-043`, `SPEC-044`, `SPEC-048`

## 5. Workflow
1. Write `pytest` unit/integration tests and `vitest` + RTL component tests.
2. Write Playwright E2E tests using `@clerk/testing` (`setupClerkTestingToken()`).
3. Run customer QA packs inside isolated worker sandboxes with SSRF egress blocks, capturing traces/screenshots to S3.

## 6. Restrictions
- Never run unrestricted live-target testing; never mark skipped/unexecuted tests as passed.

## 7. Expected Outputs
- Automated test suites, Playwright trace/screenshot artifacts, and explicit pass/fail/skip reports.

## 8. Verification Requirements
- All affected `pytest`, `vitest`, and `playwright` suites pass in CI.

## 9. Failure Handling
- Preserve traces/screenshots in S3 on failure and report exact failing assertions.
