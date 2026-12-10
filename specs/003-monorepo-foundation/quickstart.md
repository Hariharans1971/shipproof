# SPEC-003 Quickstart (Verified Local Developer Workflow)

## 1. Prerequisites
- **Node.js:** `24.22.1` LTS (`>=24.22.1 <25`)
- **pnpm:** `10.19.0`
- **Python:** `3.13.15` (`uv`-managed, `>=3.13,<3.14`)
- **uv:** `0.12.4+`

## 2. Environment Setup
1. Copy `.env.example` to `.env` at repository root.
2. Install JS/TS workspace dependencies: `pnpm install --frozen-lockfile`
3. Sync Python workspace dependencies: `uv sync --locked --all-packages --managed-python`

## 3. Starting & Stopping Local Servers
- **Start API (`:8000`):** `uv run --locked uvicorn shipproof_api.main:app --host 127.0.0.1 --port 8000` (stop with `Ctrl+C`)
- **Start Web (`:3000`):** `pnpm --filter web dev` or `pnpm --filter web start` after `pnpm build` (stop with `Ctrl+C`)
- **Start both via Turbo:** `pnpm dev` (stop with `Ctrl+C`)
- **Run worker smoke check:** `uv run --locked shipproof-worker-smoke`
- **Run all checks (individually):** `pnpm lint`, `pnpm format:check`, `pnpm typecheck`, `pnpm test`, `pnpm build`
