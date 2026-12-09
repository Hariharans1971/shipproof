# SPEC-001: Product Decisions & Working Assumptions

1. **5-Tier Commercial Model (Hypothesis):** `Free`, `Individual Pro`, `Agency`, `Business`, `Enterprise`. Prices remain unfinalized hypotheses; payment provider selection is deferred to `SPEC-056` (removed premature `Stripe` reference from `MVP_SCOPE.md`).
2. **Client Reviewer Guest Access:** `Client Reviewer` accounts do not consume paid developer seats; access is project-scoped, quota-limited, expirable, revocable, and audit-logged.
3. **Initial Pilot Segment:** Focused **Software Agency** pilot (`v0.4.0`–`v0.5.0`) prioritized over simultaneous broad enterprise/B2C rollout, while keeping MVP (`v0.1.0`–`v0.3.0`) usable by solo founders and developers.
4. **MVP Independent Retesting:** Basic independent retesting (`SPEC-033`) is mandatory in MVP (`v0.3.0`); AI-generated fix claims never count as verification proof.
5. **Roadmap & Architecture Preservation:** All 70 specifications (`SPEC-000`–`SPEC-069`) and branches in `SPECIFICATION_REGISTER.md` are preserved; all 5 architecture ADRs (`ADR-001`–`ADR-005`) remain `Proposed` pending `SPEC-002`.
6. **Spec Kit `.ps1` LF Override:** Added `.specify/scripts/powershell/*.ps1 text eol=lf` to `.gitattributes` so `specify integration status` reports `OK` without altering manifest hashes.
7. **Feature-Level Granularity (Phase C):** Expanded `SPEC-001-FR-001`–`035` with `FR-036`–`122` (`122/122` features) and `145` acceptance criteria (`122` feature + `23` core/cross-cutting) while preserving all existing identifiers.
8. **Documented Research Limitation (`FIND-012`, Pending Explicit Human Approval):** `COMPETITOR_MATRIX.md` §§1–6 (51 Stage 01 entries) rely on the header research date (`2026-12-09`) and `RESEARCH_SOURCES.md` rather than Section 7's per-row confidence column. Competitor URLs were not fetched live during Phase C; capability claims are not represented as independently verified from live URL inspection.
9. **Human Approval Gate:** `SPEC-001` status is `Verified — Pending Human Approval` (target `v0.1.0`, unreleased). Status will transition to `Verified and Approved for Merge` only upon explicit human authorization.
