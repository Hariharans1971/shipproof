"""Tests for the broker-free ShipProof worker foundation."""

from __future__ import annotations

import json
import subprocess
import sys

import pytest
from pydantic import ValidationError
from shipproof_worker.config import WorkerSettings
from shipproof_worker.main import cli, worker_status


def test_worker_status_deterministic() -> None:
    status = worker_status(WorkerSettings(app_env="test"))
    assert status == {
        "status": "ok",
        "service": "shipproof-worker",
        "version": "0.1.0",
        "environment": "test",
        "broker_required": False,
    }


def test_worker_cli_outputs_json_and_exits_zero(capsys: pytest.CaptureFixture[str]) -> None:
    code = cli()
    assert code == 0
    captured = capsys.readouterr()
    parsed = json.loads(captured.out)
    assert parsed["status"] == "ok"
    assert parsed["broker_required"] is False


def test_worker_settings_rejects_empty_env() -> None:
    with pytest.raises(ValidationError):
        WorkerSettings(app_env="")


def test_worker_cli_returns_nonzero_on_invalid_env(monkeypatch: pytest.MonkeyPatch) -> None:
    # On Windows, empty string removes env var; whitespace triggers min_length=1
    monkeypatch.setenv("APP_ENV", "   ")
    proc = subprocess.run(
        [sys.executable, "-m", "shipproof_worker.main"],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode != 0
    assert "INVALID_WORKER_CONFIG" in proc.stderr
