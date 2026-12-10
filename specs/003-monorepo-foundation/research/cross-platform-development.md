# Cross-Platform Development Strategy (Windows + Linux)

- **Local Environment:** Windows `10.0.26300.0`, PowerShell `5.1.26100.10068` (`pwsh` not installed; WSL Ubuntu not installed).
- **CI / Container Target:** Linux (`ubuntu-latest` GitHub Actions in `SPEC-005`; Linux Docker containers in `SPEC-004`).

## 1. Cross-Platform Rules for `SPEC-003`

1. **No POSIX-Only Shell Scripts in `package.json` / `turbo.json`:**
   - Never use `rm -rf`, `export VAR=...`, `&&` chaining assumptions that break in PowerShell 5.1, or `bash`-specific syntax in npm/Turbo scripts.
   - Use cross-platform Node/Python one-liners or `scripts/*.py` helpers when file operations or multi-step orchestration are needed.
2. **Line Endings (`.editorconfig` & `.gitattributes`):**
   - Preserve `.gitattributes` LF rules for `.ps1` / `.sh` / Python / TS files as needed, and `end_of_line = lf` in `.editorconfig` so `ruff format --check` and `prettier --check` behave identically on Windows and Linux.
3. **Path Handling:**
   - Use `pathlib.Path` in Python and `node:path` in TypeScript/Node scripts; never hardcode `\` or `/` in runtime code.
4. **Celery / Worker Windows Limitation (`SPEC-002` `DEC-06`):**
   - Celery `prefork` is unsupported on Windows; therefore, `SPEC-003` keeps `apps/worker` as an importable Python package + smoke entrypoint with zero live broker/prefork requirement on Windows. Full Celery worker execution runs inside Linux Docker in `SPEC-004`/`015`.
5. **`.gitignore` Safety (`verify_repo_completeness.py`):**
   - Never add broad ignore patterns (e.g., `data/` without leading `/`, or `*.md`) that could accidentally ignore `specs/` or `docs/` files. Keep runtime data exclusions explicitly rooted (e.g., `/data/`, `volumes/`, `.turbo/`, `.next/`, `.venv/`).
