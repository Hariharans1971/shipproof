---
name: functional-testing
description: Author and run Vitest, Pytest, and Playwright E2E/API functional tests for ShipProof and target QA packs.
---

# Functional Testing Skill

## Rules
1. Use `pytest` for backend unit/integration/isolation tests and `vitest` + RTL for frontend unit tests.
2. Use `microsoft/playwright` + `@clerk/testing` (`setupClerkTestingToken()`) for ShipProof E2E tests.
3. For ShipProof's QA runner against customer targets, execute only inside isolated worker sandboxes against explicitly approved targets.
4. Capture traces, screenshots, and structured results as evidence artifacts in private S3.
