---
name: product-research
description: Conduct source-backed competitor, market, and open-source engineering research for ShipProof without fabricating claims.
---

# Product Research

## 1. Purpose
Gather and verify market, competitor, license, and open-source engineering evidence without fabricating capabilities or claims.

## 2. Inputs
- Research scope, competitor list, target OSS repositories, and official URLs.

## 3. Prerequisites
- Active `SPEC-XXX` or research authorization; `RESEARCH_SOURCES.md` available.

## 4. Applicable Specifications
- `SPEC-000`, `SPEC-001`, `SPEC-002`

## 5. Workflow
1. Inspect official docs, pricing pages, and repo metadata; record research date.
2. Separate verified capabilities, marketing claims, assumptions, and unresolved questions.
3. Update `docs/research/*` and `RESEARCH_SOURCES.md`.

## 6. Restrictions
- Never invent capabilities or claim a competitor lacks a feature without evidence.
- Never claim a full source-code audit when only metadata/docs were reviewed.

## 7. Expected Outputs
- Source-backed research matrices and updated `RESEARCH_SOURCES.md`.

## 8. Verification Requirements
- Every claim maps to a verified source URL; internal links checked.

## 9. Failure Handling
- Record unverified items under *Unresolved Questions* and report gaps.
