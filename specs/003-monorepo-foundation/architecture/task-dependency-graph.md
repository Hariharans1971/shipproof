# Architecture: Turborepo Task Dependency Graph

```mermaid
flowchart TB
    BuildDeps["packages/*: build"] --> WebBuild["apps/web: build"]
    Lint["turbo lint (parallel)"] --> ESLint["JS/TS: eslint"]
    Lint --> Ruff["Python: ruff check + lint-imports"]
    Type["turbo typecheck"] --> TSC["JS/TS: tsc --noEmit"]
    Type --> Mypy["Python: mypy --strict"]
    Test["turbo test"] --> Vitest["JS/TS: vitest run"]
    Test --> Pytest["Python: pytest"]
    Dev["turbo dev (persistent, cache: false)"] --> WebDev["apps/web: next dev"]
    Dev --> ApiDev["apps/api: uvicorn --reload"]
```

- **Inputs & Cache Invalidation:**
  - Global inputs: `$TURBO_ROOT$/package.json`, `$TURBO_ROOT$/pnpm-lock.yaml`, `$TURBO_ROOT$/turbo.json`, `$TURBO_ROOT$/.env.example`.
  - Python task inputs (`lint`, `typecheck`, `test`, `format:check`): `$TURBO_DEFAULT$`, `$TURBO_ROOT$/pyproject.toml`, `$TURBO_ROOT$/uv.lock`, `pyproject.toml`, `src/**`, `tests/**`.
- **Failure Propagation & Portability:** Any non-zero exit code fails the root Turbo command immediately; all scripts avoid `&&`, `||`, `rm -rf`, and `export` for Windows PS 5.1 / Linux parity.
