---
name: documentation
description: Maintain ShipProof architecture, product, security, ADR, and governance documentation accurately and consistently.
---

# Documentation

## 1. Purpose
Keep ShipProof specifications, governance docs, ADRs, and status trackers accurate, synchronized, and free of broken links.

## 2. Inputs
- Approved spec/code changes, `RESEARCH_SOURCES.md`, `PROJECT_STATUS.md`, `CHANGELOG.md`.

## 3. Prerequisites
- `docs/governance/DOCUMENTATION_POLICY.md` reviewed.

## 4. Applicable Specifications
- `SPEC-000` through `SPEC-069`

## 5. Workflow
1. Update affected `specs/`, `docs/adr/`, `PROJECT_STATUS.md`, and `CHANGELOG.md`.
2. Reference canonical docs instead of duplicating policies.
3. Run link and file-length verification (`≤ 999` lines).

## 6. Restrictions
- Never fabricate sources, test results, or GitHub PR/issue numbers; never rewrite `docs/001-product-research` history.

## 7. Expected Outputs
- Synchronized, link-validated Markdown documentation.

## 8. Verification Requirements
- `scripts/verify_governance.py` passes with 0 broken links and 0 oversized files.

## 9. Failure Handling
- Fix broken links or inconsistencies before requesting PR review.
