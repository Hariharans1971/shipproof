# ShipProof — Coding Standards

**Governing Constitution:** [`.specify/memory/constitution.md`](../../.specify/memory/constitution.md)  
**Last Updated:** 2026-12-09

---

## 1. File Size & Modularity

- **Hard Ceiling:** **Maximum 999 lines per manually maintained source file** (never reach 1,000 lines).
- **Target Size:** **100–400 lines** where practical.
- **No Artificial Splitting:** Split by cohesive responsibility and domain boundaries—never split arbitrarily just to satisfy line counts.
- **Generated Exceptions:** Lockfiles (`pnpm-lock.yaml`, `uv.lock`), generated OpenAPI/TypeScript clients, and compiled build artifacts are exempt.

---

## 2. Backend (`apps/api` & `apps/worker`)

- **Python 3.13+**, FastAPI modular monolith organized by business domain.
- **Domain Separation:** `router.py` (HTTP), `schemas.py` (Pydantic v2), `models.py` (SQLAlchemy 2.0), `repository.py` (DB queries), `service.py` (business logic), `policies.py` (server-side RBAC), `tests/`.
- **Type Safety & Linting:** Strict `mypy` type annotations, `ruff check` & `ruff format`, no circular imports, no duplicated business logic.

---

## 3. Frontend (`apps/web` & `packages/*`)

- **Next.js (App Router)**, React, **TypeScript strict mode**, Tailwind CSS, `shadcn/ui`, Lucide React, TanStack Query, Zod, React Hook Form.
- Keep components single-purpose, accessible (WCAG 2.1/2.2), and free of client-side authorization assumptions.

---

## 4. Repository Hygiene

- Enforce LF (`\n`) line endings for source code and Markdown via `.editorconfig` and `.gitattributes`, with explicit Windows exceptions (`.ps1`, `.bat`, `.cmd` if needed).
