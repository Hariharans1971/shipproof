"""Deterministic smoke entrypoint for the ShipProof worker foundation."""

from __future__ import annotations

import json
import sys
from typing import Any

from pydantic import ValidationError
from shipproof_worker.config import WorkerSettings


def worker_status(settings: WorkerSettings | None = None) -> dict[str, Any]:
    """Return deterministic foundation worker status without queue/DB dependencies."""
    cfg = settings or WorkerSettings()
    return {
        "status": "ok",
        "service": cfg.service_name,
        "version": cfg.version,
        "environment": cfg.app_env,
        "broker_required": False,
    }


def cli() -> int:
    """CLI entrypoint for `shipproof-worker-smoke`."""
    try:
        payload = worker_status()
    except ValidationError as exc:
        print(
            json.dumps(
                {
                    "status": "error",
                    "code": "INVALID_WORKER_CONFIG",
                    "detail_count": exc.error_count(),
                }
            ),
            file=sys.stderr,
        )
        return 1
    print(json.dumps(payload))
    return 0


if __name__ == "__main__":
    raise SystemExit(cli())
