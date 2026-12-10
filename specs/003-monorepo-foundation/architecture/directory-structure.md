# Architecture: Planned Monorepo Directory Structure (`SPEC-003`)

Distinguishes **In-Scope (`SPEC-003`)** files from **Deferred** directories (`SPEC-004`+).

```text
shipproof/
├── package.json                    # [SPEC-003] Root scripts + packageManager: pnpm@10.19.0
├── pnpm-workspace.yaml             # [SPEC-003] apps/*, packages/*
├── pnpm-lock.yaml                  # [SPEC-003 Phase E] Generated lockfile
├── turbo.json                      # [SPEC-003] Task graph & cache boundaries
├── pyproject.toml                  # [SPEC-003] uv workspace + ruff/mypy/pytest/importlinter
├── uv.lock                         # [SPEC-003 Phase E] Generated Python lockfile
├── .nvmrc / .python-version        # [SPEC-003] Runtime pins (24.22.1 / 3.13)
├── .env.example                    # [SPEC-003] Safe non-secret env template
├── .prettierrc / .prettierignore   # [SPEC-003] Formatting rules
├── apps/
│   ├── web/                        # [SPEC-003] Minimal Next.js App Router foundation
│   │   ├── package.json
│   │   ├── next.config.ts
│   │   ├── tsconfig.json
│   │   ├── eslint.config.mjs
│   │   ├── postcss.config.mjs
│   │   ├── vitest.config.ts
│   │   └── src/app/{layout.tsx,globals.css,page.tsx,error.tsx}
│   ├── api/                        # [SPEC-003] Minimal FastAPI modular monolith
│   │   ├── pyproject.toml
│   │   ├── package.json            # Thin Turbo wrapper
│   │   ├── alembic/                # [DEFERRED -> SPEC-006]
│   │   └── src/{__init__.py,main.py,core/,adapters/,domains/health/,tests/}
│   └── worker/                     # [SPEC-003] Importable Python worker smoke foundation
│       ├── pyproject.toml
│       ├── package.json            # Thin Turbo wrapper
│       └── src/{__init__.py,main.py,config.py,tests/}
├── packages/
│   ├── config-typescript/          # [SPEC-003] base.json, nextjs.json, react-library.json
│   ├── config-eslint/              # [SPEC-003] base.mjs, nextjs.mjs, react-internal.mjs
│   ├── contracts/                  # [SPEC-003] Zod schemas (HealthResponse, ErrorEnvelope)
│   ├── api-client/                 # [SPEC-003] Typed fetch client + timeout + Zod validation
│   └── ui/                         # [SPEC-003] Tailwind v4 @theme, cn(), Button, StatusBadge
├── infra/                          # [DEFERRED -> SPEC-004] Docker Compose & deployment
├── .github/workflows/              # [DEFERRED -> SPEC-005] CI workflows
├── scripts/                        # [EXISTING + SPEC-003] Governance & spec validators
├── tests/                          # [SPEC-003+] Cross-stack / isolation / validator tests
└── docs/ & specs/                  # [EXISTING] Governance, ADRs, SPEC-000..003
```
