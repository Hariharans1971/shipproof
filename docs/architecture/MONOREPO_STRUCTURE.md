# ShipProof — Monorepo Structure

**Version:** 0.0.1 (Stage 01)  
**Last Updated:** 2026-12-09

---

## 1. Target Repository Layout (Implemented in Stage 02+)

```text
shipproof/
├── apps/
│   ├── web/                     # Next.js (App Router, TypeScript, Tailwind, shadcn/ui, React Flow)
│   ├── api/                     # FastAPI modular monolith (Python, uv, SQLAlchemy, Alembic)
│   └── worker/                  # Celery background workers & Playwright/scanner sandboxes
├── packages/
│   ├── ui/                      # Shared React/shadcn UI primitives (if split from apps/web)
│   ├── contracts/               # Shared OpenAPI-generated TS types & Zod schemas
│   └── config/                  # Shared ESLint, TypeScript, Tailwind configs
├── infrastructure/
│   ├── docker/                  # Dockerfiles & docker-compose.yml (Postgres, Valkey, SeaweedFS/RustFS)
│   └── github/                  # CI/CD workflow templates
├── docs/                        # Product, Research, Architecture, ADRs, Security, Testing, Releases
├── scripts/                     # Repo verification, link-checking, migration helpers
├── tests/                       # Cross-stack E2E & tenant-isolation integration suites
├── .agents/                     # Canonical Antigravity rules & reusable SKILL.md packages
├── .github/                     # Copilot instructions & GitHub Actions workflows
├── AGENTS.md                    # Canonical AI coding agent governance
├── turbo.json                   # Turborepo task pipeline
├── pnpm-workspace.yaml          # pnpm workspace definition
└── pyproject.toml               # Python workspace / uv configuration
```

---

## 2. Code Organization & File-Size Rules

- **1,000-Line Hard Ceiling:** No manually maintained source file may reach 1,000 lines.
- **Target File Size:** 100–400 lines per file.
- **Generated Exceptions:** Lockfiles (`pnpm-lock.yaml`, `uv.lock`), generated OpenAPI TypeScript clients, and compiled build artifacts are exempt and must live in designated generated paths.
- **Domain Separation in `apps/api/src/domains/<domain>/`:**
  - `router.py` (HTTP endpoints only)
  - `schemas.py` (Pydantic request/response models)
  - `models.py` (SQLAlchemy ORM models)
  - `repository.py` (Database queries only)
  - `service.py` (Business logic)
  - `policies.py` (Resource-level RBAC)
  - `tests/` (Unit & integration tests)
