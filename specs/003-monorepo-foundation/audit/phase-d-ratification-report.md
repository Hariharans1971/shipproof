# SPEC-003 Phase D: Human Decision Ratification Report

- **Ratification Date:** `2026-12-10`
- **Authorizing Role:** Product Owner (Explicit Phase D Human Authorization)
- **Branch / Base:** `chore/003-monorepo-foundation` / `f700812` (`v0.1.0` unreleased)
- **Scope Note:** This ratification approves the `12` Phase D decisions subject to their documented conditions. It does **not** authorize Phase E application implementation, dependency installation, lockfile generation, or Git integration.

---

## 1. Ratified Decisions (`PROP-003-01` – `PROP-003-07`, `OQ-003-01` – `OQ-003-05`)

| ID | Topic | Ratified Status | Binding Conditions & Required Verification |
| :--- | :--- | :--- | :--- |
| `PROP-003-01` | Runtime Baseline | **Accepted with conditions** | Approve Node.js `24` (`24.22.1` candidate) and Python `3.13` (`3.13.17`+ maintained patch candidate). Require exact selected pins before Phase E; do not overwrite/remove system Python; prefer isolated `uv`-managed Python where supported. |
| `PROP-003-02` | Package Manager Baseline | **Accepted with conditions** | Approve `pnpm 10.19.0` and `uv 0.12.4` as initial dev candidates. Verify compatibility with actual selected dependencies; record exact versions; no unnecessary global upgrades. |
| `PROP-003-03` | Python Workspace | **Accepted** | Approve single root `uv` workspace (`apps/api`, `apps/worker`), one root `uv.lock`, independent distributions, and workspace-wide dependency + import verification. |
| `PROP-003-04` | Tailwind & shadcn | **Accepted with conditions** | Approve Tailwind CSS v4 and compatible `shadcn` conventions. Limit `SPEC-003` to minimum UI primitives; no complete component library; do not install `shadcn` CLI unless required by an approved task; full design system belongs to `SPEC-013`. |
| `PROP-003-05` | TypeScript & ESLint | **Accepted with conditions** | **Reject `TypeScript 7.0.2`** on peer-compatibility evidence. Approve `TypeScript 6.0.3` and `ESLint 10` as **candidates only**. Require actual peer resolution, lint, typecheck, and `next build` verification. `TS 5.x` and `ESLint 9.x` are fallback candidates requiring documented evidence and further approval. |
| `PROP-003-06` | Worker Foundation | **Accepted** | Approve independent broker-free worker (`worker_status()` smoke check + config validation). Zero Celery, Redis, Valkey, or external provider dependencies (`SPEC-015` owns real jobs). |
| `PROP-003-07` | Portable Scripts | **Accepted** | Approve Windows PowerShell `5.1`-compatible and Linux-compatible task execution using portable Node/Python wrappers, individual exit-code verification, and failure propagation. |
| `OQ-003-01` | `pnpm` Version | **Resolved** | Retain `pnpm 10.19.0` subject to `PROP-003-02` conditions; do not upgrade solely because a newer version exists. |
| `OQ-003-02` | Python Package Layout | **Conditionally resolved** | Preserve `apps/api/src/{domains,core,adapters}/` and `apps/worker/src/`. Approve Hatchling mapping for validation; require full editable, wheel, and external-directory isolation matrix (`T12.3`). Stop and present alternatives if it fails; never silently amend `SPEC-002`. |
| `OQ-003-03` | TypeScript Compatibility | **Conditionally resolved** | Apply `PROP-003-05` candidate/fallback policy; do not use `TypeScript 7.0.2`. |
| `OQ-003-04` | Shared Package Exports | **Resolved** | Approve raw TypeScript exports with explicit package export maps and Next.js `transpilePackages`; require boundary, typecheck, and `next build` verification; do not claim suitability for external publication. |
| `OQ-003-05` | `import-linter` Ownership | **Resolved** | Approve local `import-linter` configuration and execution in `SPEC-003`; CI enforcement remains owned by `SPEC-005`. |

---

## 2. Residual Risk Gate Policy

Ratification does **not** constitute blanket acceptance of runtime risks. All `12` runtime gates (`exact dependency availability`, `peer compatibility`, `Python security patch`, `Hatchling editable install`, `wheel isolation`, `ESLint + Next.js flat-config`, `cross-language contract parity`, `transitive licenses`, `vulnerabilities`, `Turbo cache correctness`, `Windows runtime`, `Linux CI parity in SPEC-005`) remain **Open** until actual execution evidence is recorded in Phase E/F.
