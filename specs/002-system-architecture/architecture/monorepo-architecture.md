# Canonical Monorepo Structure (`Turborepo + pnpm + uv`)

**Requirements:** `SPEC-002-AR-001`, `SPEC-002-AR-002`, `SPEC-002-AR-024` | **Related ADR:** `ADR-001` (`Proposed`)

## 1. Canonical Structure Decision (`apps/api/src/domains/` vs. `apps/api/app/modules/`)

- **Provisional Canonical Choice:** **`apps/api/src/domains/`** (over `apps/api/app/modules/`).
- **Rationale:** Aligns with `fastapi-development/SKILL.md`, cleanly separates `src/` Python package root from `alembic/` and `pyproject.toml`, avoids `app/app` nesting, and supports `uv` workspace editable installs (`apps/worker` importing shared core/domain contracts cleanly).

## 2. Reconciled Repository Layout (`SPEC-003`)

```text
shipproof/
├── apps/
│   ├── web/                        # Next.js App Router (src/app, components)
│   ├── api/                        # FastAPI modular monolith (uv workspace)
│   │   ├── pyproject.toml
│   │   ├── alembic/versions/{platform,tenant}/
│   │   └── src/{main.py,core/,adapters/,domains/<domain>/}
│   └── worker/                     # Celery + Valkey Linux Docker workers
│       ├── pyproject.toml
│       └── src/{celery_app.py,tasks/}
├── packages/
│   ├── ui/                         # Shared shadcn/ui + Radix + design tokens
│   ├── api-client/                 # Generated OpenAPI TypeScript + Zod client
│   ├── contracts/                  # Shared JSON schemas / enums / error codes
│   ├── config-eslint/              # Shared ESLint rules
│   └── config-typescript/          # Shared strict tsconfig bases
├── infra/{docker,deployment,monitoring}/
├── scripts/                        # Governance & spec validators
├── tests/                          # Cross-stack E2E, isolation & validator fixtures
├── docs/ & specs/                  # Governance, research, ADRs, SPEC-000..069
└── .agents/ & .specify/            # Antigravity skills & Spec Kit v1.4.9
```

- **Docker & Turbo:** `infra/docker/` builds `apps/api` and `apps/worker` from repo root context (`uv.lock`); `turbo.json` orchestrates `build`, `lint`, `typecheck`, `test` across JS/TS and wrapped `uv run` Python tasks.
- **Line-Ceiling & Generated Exceptions:** `pnpm-lock.yaml`, `uv.lock`, generated `packages/api-client/*`, and `.specify/` / `speckit-*` are exempt from `<= 999` lines; manual files stay `<= 999` lines (target `100`–`400`). No monorepo scaffolding is created in `SPEC-002`.
