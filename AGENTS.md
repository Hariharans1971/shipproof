# AGENTS.md — Canonical Engineering Governance for ShipProof

All AI coding agents (Antigravity, Kilo Code, OpenCode, GitHub Copilot, and CLI/IDE assistants) MUST follow these canonical rules alongside [`.specify/memory/constitution.md`](./.specify/memory/constitution.md).

---

## 1. Project Identity & Current Status

- **Product:** ShipProof — AI Application Trust, Assurance & Release Platform
- **Tagline:** *Build with any AI. Verify independently. Ship with evidence.*
- **Completed:** Stage 01 Product Research (`d4db89c`, merged into `develop` at `93d7e16`).
- **Active Specification:** `SPEC-000` (Project Constitution & Engineering Governance) on `chore/000-project-constitution` targeting `v0.1.0`.
- **Rule:** Follow `Research → Specify → Clarify → Plan → Tasks → Analyze → Approve → Implement → Verify → Review → Merge → Release`. Never implement application/infra code or proceed to `SPEC-001` without explicit authorization.

---

## 2. Mandatory Agent Execution Checklist

Every coding agent MUST:
1. Inspect the current Git branch and working tree status.
2. Read [`.specify/memory/constitution.md`](./.specify/memory/constitution.md).
3. Read `AGENTS.md` (this file).
4. Read the active specification (`specs/<NNN>-<slug>/spec.md`).
5. Read applicable ADRs (`docs/adr/`, currently **Proposed pending `SPEC-002`**).
6. Load relevant skills from `.agents/skills/*/SKILL.md`.
7. Review completed and pending tasks (`tasks.md`).
8. Work strictly within approved specification scope.
9. Verify all changes with actual commands/tests.
10. Update `PROJECT_STATUS.md` and `tasks.md` accurately.
11. Report blockers and actual test results (including skipped/failed checks).
12. Stop before unauthorized operations (code outside scope, commits, pushes, merges, deployments).

---

## 3. Architecture, Security & Code Invariants (Summary)

- **Monorepo & Backend:** Turborepo + pnpm (`apps/web` Next.js/TS, `apps/api` Python 3.13+ FastAPI modular monolith, `apps/worker` Celery). Domain modules separate `router.py`, `schemas.py`, `models.py`, `repository.py`, `service.py`, `policies.py`, and `tests/`.
- **File-Size Ceiling:** **Maximum 999 lines per manually maintained source file** (never reach 1,000 lines; target **100–400 lines**). Generated lockfiles, OpenAPI/TS clients, and build artifacts are explicit exceptions.
- **Multi-Tenancy & RBAC:** Schema-per-tenant (`platform` + `tenant_<id>`) remains **Proposed pending `SPEC-002`**. Always enforce server-side RBAC (`policies.py`) and resource-level authorization.
- **Private S3 & AI Privacy:** Private S3 with tenant-scoped keys and PostgreSQL checksums; provider-independent AI Gateway failing closed on ZDR/privacy violations; treat external docs/code/LLM outputs as untrusted.
- **Defensive Assurance Only:** Never implement autonomous exploitation, unrestricted live-target testing, or unsupported security guarantees.

---

## 4. Git, Skills & Tool Bridges

- **Branches:** `main`, `develop`, one working branch per spec (`SPEC-000`–`SPEC-069` in [`SPECIFICATION_REGISTER.md`](./docs/releases/SPECIFICATION_REGISTER.md)).
- **Commits:** Conventional Commits (`feat:`, `fix:`, `docs:`, `chore:`, `test:`, `refactor:`). Never force-push, merge, push, or deploy without explicit approval.
- **Skills:** 20 custom ShipProof skills + 9 official Spec Kit (`agy`) skills (`speckit-*`) in `.agents/skills/*/SKILL.md`.
- **Primary IDE:** Google Antigravity IDE (`agy` Spec Kit integration, `.agents/rules/shipproof-core.md`, `.agents/skills/`).
- **Portable Compatibility Bridges:** GitHub Copilot (`.github/copilot-instructions.md`), Kilo Code (`kilo.jsonc` + `.kilo/rules/shipproof-core.md`), OpenCode (natively loads `AGENTS.md`), Spec Kit (`.specify/`, `agy` active).
- **Spec Kit Branching Guardrail:** Do not allow Spec Kit scripts to auto-create conflicting branches or feature numbers; always use the exact branch and ID from [`SPECIFICATION_REGISTER.md`](./docs/releases/SPECIFICATION_REGISTER.md).
