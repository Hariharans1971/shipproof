# ShipProof — Change Management Procedure

**Governing Constitution:** [`.specify/memory/constitution.md`](../../.specify/memory/constitution.md)  
**Last Updated:** 2026-12-09

---

## 1. Scope & Specification Changes

Once a specification (`SPEC-XXX`) reaches `Approved` status, any change to requirements, scope, architecture, or target release requires a formal Change Request:

1. **Identify Impact:** Document affected `SPEC-XXX-FR-NNN`, `NFR`, `AC`, `TASK`, `TEST`, and downstream specifications in [`SPECIFICATION_REGISTER.md`](../releases/SPECIFICATION_REGISTER.md).
2. **Propose Change:** Record the rationale, trade-offs, and migration/rollback impact in the specification's `decisions.md` (or a new `ADR-NNN` if architectural).
3. **Human Approval:** Obtain explicit human approval before modifying approved scope or advancing implementation.
4. **Update Traceability:** Re-run specification consistency analysis and update `PROJECT_STATUS.md` and `CHANGELOG.md`.

---

## 2. Constitution Amendments

Amendments to `.specify/memory/constitution.md` require:
1. Written proposal documenting why existing principles are insufficient.
2. Impact review across `AGENTS.md`, `docs/governance/`, and active `specs/`.
3. Explicit human ratification, version bump (SemVer), and updated `Last Amendment Date`.
