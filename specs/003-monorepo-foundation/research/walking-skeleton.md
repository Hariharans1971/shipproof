# Minimal Walking Skeleton Proposal (`SPEC-003`)

## 1. End-to-End Scope

The `SPEC-003` walking skeleton proves the entire monorepo toolchain works end-to-end without implementing customer features:

1. **`apps/api` (FastAPI):**
   - Boots via `uvicorn shipproof_api.main:app` (configured via `pydantic-settings`, logging via `structlog`).
   - Exposes `GET /api/v1/health` returning `{ "status": "ok", "service": "shipproof-api", "version": "0.1.0", "environment": "development" }`.
   - Exposes OpenAPI 3.1 schema at `/openapi.json`.
2. **`packages/contracts` & `packages/api-client`:**
   - `@shipproof/contracts` defines `HealthResponseSchema` (Zod) matching `/api/v1/health`.
   - `@shipproof/api-client` exports `getHealth(baseUrl)` using typed `fetch` + Zod validation.
3. **`packages/ui`:**
   - Exports `cn()` utility, Tailwind v4 theme tokens, and minimal `StatusBadge` / `Button` primitives.
4. **`apps/web` (Next.js App Router):**
   - Renders a minimal ShipProof Foundation Status page (`src/app/page.tsx`) using `@shipproof/ui`.
   - Includes a client/server connectivity check calling `getHealth()` against `NEXT_PUBLIC_API_URL` and rendering verified/unreachable state cleanly.
5. **`apps/worker` (Python Worker Foundation):**
   - Importable `shipproof_worker` package (`src/shipproof_worker/main.py` / `health.py`) with validated settings and a deterministic smoke check (`worker_status()`), requiring **no** live Valkey/Redis broker.
6. **Quality & Packaging Verification:**
   - `pnpm build`, `pnpm lint`, `pnpm typecheck`, `pnpm test`, `pnpm format:check`, `uv sync --frozen`, `uv run ruff check/format --check`, `uv run mypy`, `uv run pytest`, and `verify_governance.py` all pass.
