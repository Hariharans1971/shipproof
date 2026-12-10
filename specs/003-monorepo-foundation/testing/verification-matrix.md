# SPEC-003: Verification Matrix

| Check Category | Exact Command (Phase F) | Expected Outcome | Local vs. CI |
| :--- | :--- | :--- | :--- |
| **Frozen JS Install** | `pnpm install --frozen-lockfile` | Exit `0`, lockfile unchanged | Local (Win) + CI (`SPEC-005`) |
| **Frozen Python Sync** | `uv sync --frozen` | Exit `0`, `uv.lock` unchanged | Local (Win) + CI (`SPEC-005`) |
| **Lint** | `pnpm lint` | `0` ESLint, Ruff, `import-linter` errors | Local (Win) + CI (`SPEC-005`) |
| **Format** | `pnpm format:check` | `0` Prettier / Ruff format diffs | Local (Win) + CI (`SPEC-005`) |
| **Typecheck** | `pnpm typecheck` | `0` `tsc --noEmit` & `mypy --strict` errors | Local (Win) + CI (`SPEC-005`) |
| **Unit & Smoke Tests** | `pnpm test` | `100%` Vitest & Pytest pass offline | Local (Win) + CI (`SPEC-005`) |
| **Production Build** | `pnpm build` | `packages/*` + `next build` exit `0` | Local (Win) + CI (`SPEC-005`) |
| **Python Isolation** | External-`cwd` import of `shipproof_api` & `shipproof_worker` | Exit `0`, zero `src` collision | Local (Win) + CI (`SPEC-005`) |
| **Security & License** | `pnpm audit` + `uv run pip-audit` + lockfile license check | `0` AGPL/GPL/SSPL, `0` High/Crit CVEs | Local (Win) + CI (`SPEC-005`) |
| **Governance & Specs** | `python scripts/verify_governance.py`, `verify_spec_001.py`, `002`, `003`, `verify_repo_completeness.py` | Exit `0`, `<= 999` lines/file, `0` secrets | Local (Win) + CI (`SPEC-005`) |
