---
name: architecture-review
description: Review system design, monorepo boundaries, ADRs, and domain modularity against ShipProof architectural standards.
---

# Architecture Review Skill

## Checklist
1. Verify Turborepo/domain modularity (`apps/web`, `apps/api`, `apps/worker`, `packages/*`).
2. Confirm no circular dependencies between `apps/api` domain modules.
3. Verify no manual source file approaches the 1,000-line ceiling (target 100–400 lines).
4. Ensure significant structural decisions are recorded as ADRs under `docs/adr/`.
5. Confirm multi-tenant, storage, and AI privacy invariants are preserved.
