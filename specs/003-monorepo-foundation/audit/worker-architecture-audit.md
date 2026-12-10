# SPEC-003 Phase C: Worker Architecture Audit

- **Scope:** Minimal, separately installable `shipproof-worker` (`apps/worker/src/`) preserving `SPEC-015` ownership of real Celery/Valkey execution.
- **Verified Design Constraints:**
  1. **Zero Infrastructure Dependencies:** No database, no Redis/Valkey, no Celery, and no external API/AI provider dependencies in `apps/worker/pyproject.toml` or source code.
  2. **Independent Entry Point:** Console script `shipproof-worker-smoke = "shipproof_worker.main:cli"` + importable `worker_status()` function.
  3. **Deterministic Output & Failure Mode:** Valid `WorkerSettings` emits deterministic JSON (`status`, `service`, `version`, `environment`) and exits `0`; invalid `WorkerSettings` fails fast with a non-zero exit code and sanitized error message.
  4. **Isolation:** Mapped via Hatchling `"src" = "shipproof_worker"` so it coexists cleanly with `shipproof_api` in the shared `.venv`.
