# SPEC-001: Research Summary

**Research Dates:** `2026-12-09` (Stage 01 + SPEC-001 Phase A)
**Sources:** [`docs/research/RESEARCH_SOURCES.md`](../../docs/research/RESEARCH_SOURCES.md)

## Key Findings

1. **63-Competitor Landscape:** Audited 51 initial competitors plus 12 additional tools (`Qualys TotalAppSec`, `DeepSource`, `GitHub Copilot Code Review`, `Bugster`, `LambdaTest`, `Testim`, `mabl`, `Better Stack`, `LaunchDarkly`, `OneTrust`, `Helicone`, `Fiddler AI`), separating verified capabilities from marketing claims and unverified assumptions.
2. **Initial Primary Customer Focus:** **Software Development Agencies** delivering client web/AI applications are recommended as the initial pilot segment because they face acute milestone acceptance disputes, SOW-to-delivery gaps, and handover friction—while keeping B2C (freelancers, founders, indie creators) and B2B (SaaS teams, buyers, enterprises) supported on the roadmap.
3. **Differentiator Validation:** Individual pieces exist across competitors (e.g., Cycode/Wiz graphs, Jama traceability, TestSprite/Bugster QA, Vanta/Drata Trust Centers, Strix evidence artifacts), so ShipProof's differentiation hypothesis rests on **combining** Promise-to-Product, defensive QA/security, independent retesting, and client handover passports—pending pilot customer validation.
4. **Spec Kit CRLF/LF Warning Resolved:** Confirmed all 6 `.specify/scripts/powershell/*.ps1` mismatches were purely CRLF/LF normalization; resolved via `.gitattributes` override (`.specify/scripts/powershell/*.ps1 text eol=lf`).
