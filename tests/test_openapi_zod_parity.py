"""Executable cross-language parity test: FastAPI OpenAPI vs @shipproof/contracts Zod."""

from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path

from fastapi.testclient import TestClient
from shipproof_api.main import create_app

ROOT = Path(__file__).resolve().parent.parent


def test_openapi_matches_zod_contracts() -> None:
    client = TestClient(create_app())
    openapi = client.get("/openapi.json").json()
    schemas = openapi["components"]["schemas"]

    health_props = set(schemas["HealthResponse"]["properties"].keys())
    health_req = set(schemas["HealthResponse"].get("required", []))
    error_props = set(schemas["ErrorBody"]["properties"].keys())

    health_sample = client.get("/api/v1/health").json()
    error_sample = client.get("/api/v1/does-not-exist").json()

    env = os.environ.copy()
    env["PARITY_HEALTH_JSON"] = json.dumps(health_sample)
    env["PARITY_ERROR_JSON"] = json.dumps(error_sample)

    pnpm_cmd = "pnpm.cmd" if os.name == "nt" else "pnpm"
    res = subprocess.run(
        [pnpm_cmd, "--filter", "@shipproof/contracts", "exec", "vitest", "run"],
        cwd=str(ROOT),
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert res.returncode == 0, f"Zod parity failed:\nSTDOUT:{res.stdout}\nSTDERR:{res.stderr}"
    assert health_props == {"status", "service", "version", "environment"}
    assert error_props == {"code", "message", "correlation_id", "details"}
    assert len(health_req) >= 3
