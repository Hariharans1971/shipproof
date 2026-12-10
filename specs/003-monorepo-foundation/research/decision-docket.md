# SPEC-003 Phase A.1: Complete Decision & Open-Question Docket

> **Governance Rule:** All items below remain **`Proposed`** until explicit human authorization in Phase B/C.

---

## 1. Proposed Decisions (`PROP-003-01` – `PROP-003-07`)

### `PROP-003-01`: Runtime Baseline Pinning
- **Original Proposal:** Pin local baseline runtimes to Node.js 24 LTS (`>=24.22.1 <27`) and Python 3.13 (`>=3.13,<3.14`) for `SPEC-003`.
- **Verified Evidence:** Local `Node v24.22.1` and `Python 3.13.1` verified. Python `3.13.17` (last binary) / `3.13.18` (latest security patch, Oct 2026) fix SSL/Expat/tarfile/Windows-mimetypes CVEs.
- **Recommended Decision:** Keep `Node 24.22.1` LTS (`>=24.22.1 <25`); keep `requires-python = ">=3.13,<3.14"` and recommend patching local Python `3.13.1` -> `3.13.17+` before Phase C implementation.
- **Alternatives:** Upgrade to Node 26 Active LTS now; remain on unpatched `3.13.1`.
- **Rationale:** Minimizes churn on Node while addressing known Python 3.13.1 CVEs.
- **Risks:** Unpatched `3.13.1` retains known stdlib CVEs until updated.
- **Implementation Validation:** `node -v`, `python --version`, `uv run python --version`.
- **Human Approval Required:** Yes.

### `PROP-003-02`: Package Manager Pinning (`pnpm` & `uv`)
- **Original Proposal:** Standardize `pnpm 10.19.0+` (`packageManager` field) and `uv 0.12.4+`.
- **Verified Evidence:** Local `pnpm 10.19.0` and `uv 0.12.4` verified; upstream latest are `pnpm 12.28.0` and `uv 0.13.13`.
- **Recommended Decision:** Pin exact `"packageManager": "pnpm@10.19.0"` in root `package.json` and require `uv >=0.12.4` (no forced local upgrade for `SPEC-003`).
- **Alternatives:** Require immediate upgrade to `pnpm 12.28.0` and `uv 0.13.13`.
- **Rationale:** Avoids blocking local environment while keeping CI deterministic via `packageManager`.
- **Risks:** Minor lockfile format differences if CI uses a different `uv` minor version.
- **Implementation Validation:** `pnpm install --frozen-lockfile`, `uv sync --frozen`.
- **Human Approval Required:** Yes.

### `PROP-003-03`: Root `uv` Workspace & Single `uv.lock`
- **Original Proposal:** Use root `pyproject.toml` `[tool.uv.workspace]` covering `apps/api` and `apps/worker` with a single `uv.lock`.
- **Verified Evidence:** `uv 0.12.4` supports `[tool.uv.workspace]`; `SPEC-002` `monorepo-architecture.md` specifies root-context Docker builds using `uv.lock`.
- **Recommended Decision:** Adopt single root `pyproject.toml` `[tool.uv.workspace]` + root `uv.lock` + root `.venv/`.
- **Alternatives:** Separate `uv.lock` per app.
- **Rationale:** Eliminates dependency skew between API and worker and simplifies Docker/CI.
- **Risks:** Both apps must share compatible Python/dependency constraints (both use `3.13`).
- **Implementation Validation:** `uv lock --check`, `uv sync --frozen`.
- **Human Approval Required:** Yes.

### `PROP-003-04`: Tailwind CSS v4 & `shadcn` CLI
- **Original Proposal:** Use Tailwind CSS v4 (`4.3.5`) CSS-first `@theme` + `shadcn` CLI (`4.24.1`) in `packages/ui` and `apps/web`.
- **Verified Evidence:** `tailwindcss@4.3.5`, `@tailwindcss/postcss@4.3.5`, and `shadcn@4.24.1` verified on npm (MIT).
- **Recommended Decision:** Adopt Tailwind v4 (`4.3.5`) + `@tailwindcss/postcss` + `shadcn@4.24.1`.
- **Alternatives:** Tailwind v3.4 legacy JS config.
- **Rationale:** Matches current `shadcn` CLI v4 defaults.
- **Risks:** PostCSS/CSS-first setup in monorepo `packages/ui` requires `next build` verification.
- **Implementation Validation:** `pnpm build` (`next build`) rendering styled `packages/ui` components.
- **Human Approval Required:** Yes.

### `PROP-003-05`: TypeScript & ESLint Compatibility Pin
- **Original Proposal:** Test `TypeScript 7.0.2` vs `5.x` compatibility with `Next.js 16.5.1` and `eslint` in Phase B/C before locking.
- **Verified Evidence:** Direct npm metadata shows `eslint-config-next@16.5.1` and `typescript-eslint@8.75.0` both enforce `peerDependencies: { "typescript": ">=4.8.4 <6.1.0" }`. **`typescript@7.0.2` is incompatible.** `typescript@6.0.3` is published on npm and satisfies `<6.1.0`.
- **Recommended Decision:** Reject `typescript@7.0.2`; recommend **`typescript@~6.0.3`** (with `5.8.x` fallback if needed) alongside `eslint@^10.16.0` / `eslint-config-next@^16.5.1`.
- **Alternatives:** Pin `typescript@5.8.x` or downgrade `eslint` to `9.x` if ESLint 10 plugin conflicts arise.
- **Rationale:** Direct peer-dependency evidence rules out `7.0.2`.
- **Risks:** `eslint-config-next@16.5.1` runtime behavior under ESLint `10.16.0` is metadata-compatible but untested.
- **Implementation Validation:** `pnpm install`, `pnpm lint`, `pnpm typecheck`.
- **Human Approval Required:** Yes.

### `PROP-003-06`: Broker-Free Worker Foundation
- **Original Proposal:** Keep `apps/worker` (`SPEC-003`) as an importable Python package + smoke CLI without requiring live Valkey/Celery.
- **Verified Evidence:** `SPEC-002` `DEC-06` confirms Celery `prefork` is unsupported on Windows; Valkey/Docker arrive in `SPEC-004`, Celery queues in `SPEC-015`.
- **Recommended Decision:** Keep `apps/worker` broker-free (`worker_status()` smoke check) in `SPEC-003`.
- **Alternatives:** Install Celery + require Docker Valkey in `SPEC-003`.
- **Rationale:** Preserves `SPEC-003` scope and Windows compatibility.
- **Risks:** None for `SPEC-003`; broker integration deferred to `SPEC-004`/`015`.
- **Implementation Validation:** `uv run --package shipproof-worker pytest`.
- **Human Approval Required:** Yes.

### `PROP-003-07`: Cross-Platform Portable Scripts
- **Original Proposal:** Use Node/Python cross-platform wrapper scripts (no `bash`-only or `pwsh`-only syntax) in `package.json` / `turbo.json`.
- **Verified Evidence:** Local environment runs Windows PowerShell `5.1.26100.10068` (`pwsh` missing, WSL Ubuntu missing); CI runs Linux.
- **Recommended Decision:** Prohibit `&&`, `||`, `rm -rf`, and `export` in `package.json`/`turbo.json`; use portable commands/scripts.
- **Alternatives:** Require `pwsh` or WSL Ubuntu locally.
- **Rationale:** Works out-of-the-box on the observed developer machine and Linux CI.
- **Risks:** Slightly more verbose wrapper scripts.
- **Implementation Validation:** Execute all `pnpm` and `turbo` tasks on Windows PowerShell 5.1.
- **Human Approval Required:** Yes.

---

## 2. Open Questions (`OQ-003-01` – `OQ-003-05`)

| ID | Original Question | Verified Evidence & Recommended Resolution | Alternatives | Risks & Validation | Approval |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `OQ-003-01` | Pin `packageManager` to `pnpm@10.19.0` or require upgrading to `12.28.0`? | **Recommend `pnpm@10.19.0`** (`PROP-003-02`); avoids mandatory local upgrade while remaining deterministic. | Upgrade to `12.28.0`. | Revisit in `SPEC-005` if CI needs v12 features. Validate `pnpm install --frozen-lockfile`. | Yes |
| `OQ-003-02` | Should `apps/api` source live under `apps/api/src/{main.py,core,domains}` or `apps/api/src/shipproof_api/...`? | **Recommend `apps/api/src/{main.py,core,adapters,domains}`** to preserve ratified `SPEC-002` `AUD-003` path without conflict, using explicit `pythonpath = ["src"]` and wheel package mapping. | `src/shipproof_api/` (requires `SPEC-002` doc amendment). | Verify editable install, `pytest`, `mypy`, and wheel build in Phase C. | Yes |
| `OQ-003-03` | Target `TypeScript 7.0.2` or `5.8.x`? | **Resolved by registry metadata:** `7.0.2` is rejected (`eslint-config-next` requires `<6.1.0`). **Recommend `~6.0.3`** (fallback `5.8.x`). | `5.8.x` only. | Validate `pnpm lint` + `pnpm typecheck` in Phase C. | Yes |
| `OQ-003-04` | Export raw TS (`transpilePackages`) or compiled `dist/` from `packages/contracts`? | **Recommend raw TS (`transpilePackages`) in `SPEC-003`**, with `tsconfig` `noEmit` typecheck; keeps `SPEC-003` simple while preserving `packages/contracts/dist/` option later. | Add `tsup` build step now. | Validate `apps/web` + `vitest` imports from `@shipproof/contracts` and `@shipproof/api-client`. | Yes |
| `OQ-003-05` | Enforce `import-linter` in `SPEC-003` `pnpm lint` or configure in `SPEC-003` and gate in `SPEC-005`? | **Recommend configuring `[tool.importlinter]` in `SPEC-003`** and running it in `lint` (or dedicated script), with CI enforcement in `SPEC-005`. | Defer `import-linter` entirely to `SPEC-005`. | Validate `uv run lint-imports` against `apps/api/src/domains/`. | Yes |
