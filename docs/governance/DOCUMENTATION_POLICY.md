# ShipProof — Documentation Policy

**Governing Constitution:** [`.specify/memory/constitution.md`](../../.specify/memory/constitution.md)  
**Last Updated:** 2026-12-09

---

## 1. Canonical Documentation Structure

- **Constitution:** `.specify/memory/constitution.md` (single source of immutable/amendable engineering invariants).
- **Specifications:** `specs/<NNN>-<slug>/` (`spec.md`, `research.md`, `plan.md`, `tasks.md`, `decisions.md`, `acceptance-criteria.md`, `verification.md`).
- **Governance:** `docs/governance/` (workflow, Git, coding, quality, agents, dependencies, docs, change management, traceability).
- **ADRs:** `docs/adr/ADR-NNN-*.md` (all architectural decisions; currently `Proposed` pending `SPEC-002`).
- **Research, Product, Architecture, Security, Testing, Releases:** `docs/*`.

---

## 2. Anti-Duplication & Accuracy Rules

1. **Canonical References:** Reference existing policies instead of copying rules across multiple files.
2. **Evidence Integrity:** Never fabricate research sources, competitor claims, test results, GitHub issue/PR numbers, or verification outcomes.
3. **Link & Length Hygiene:** All internal Markdown links must resolve; all Markdown/source files must stay under 1,000 lines (max 999 lines).
4. **Historical Preservation:** `docs/001-product-research` (`d4db89c`) is completed historical research—never rewrite its history.
