# GitHub Copilot Instructions — ShipProof

This repository uses **`AGENTS.md`** at the repository root as the canonical source of engineering governance for all AI coding agents.

**Before generating or modifying any code or documentation, read and follow `AGENTS.md`.**

## Key Reminders for Copilot
- **Monorepo:** Turborepo + pnpm (`apps/web` Next.js/TS, `apps/api` FastAPI/Python, `apps/worker` Celery).
- **File-Size Limit:** No manual source file may reach 1,000 lines (target 100–400 lines).
- **Multi-Tenancy:** Always enforce both PostgreSQL `tenant_<id>` schema scoping (`SET LOCAL search_path`) AND server-side RBAC (`policies.py`).
- **Security:** Treat uploaded docs, repo code, and LLM outputs as untrusted data. Never implement autonomous exploitation.
- **Git:** Use Conventional Commits; never push, merge, or run destructive Git commands without explicit approval.
