"""16-point Python packaging & isolation verification tests."""

from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _run_external_import(python_exe: str, code: str) -> subprocess.CompletedProcess[str]:
    env = {k: v for k, v in os.environ.items() if k.upper() != "PYTHONPATH"}
    return subprocess.run(
        [python_exe, "-c", code],
        cwd=tempfile.gettempdir(),
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )


def test_editable_workspace_isolation_and_no_src_collision() -> None:
    code = """
import shipproof_api, shipproof_api.main, shipproof_api.domains.health.router
import shipproof_worker, shipproof_worker.main
api_loc = shipproof_api.__file__
wrk_loc = shipproof_worker.__file__
assert 'shipproof_api' in api_loc or 'apps/api/src' in api_loc.replace('\\\\', '/'), api_loc
assert 'shipproof_worker' in wrk_loc or 'apps/worker/src' in wrk_loc.replace('\\\\', '/'), wrk_loc
try:
    import src
    raise AssertionError(f'Unexpected generic src import: {src.__file__}')
except ModuleNotFoundError:
    pass
print('EDITABLE_OK')
"""
    res = _run_external_import(sys.executable, code)
    assert res.returncode == 0, f"STDOUT:{res.stdout}\nSTDERR:{res.stderr}"
    assert "EDITABLE_OK" in res.stdout


def test_wheels_build_exclude_tests_and_install_in_isolated_venv() -> None:
    with tempfile.TemporaryDirectory() as td:
        td_path = Path(td)
        dist_dir = td_path / "dist"
        dist_dir.mkdir()

        for pkg_dir in (ROOT / "apps/api", ROOT / "apps/worker"):
            b = subprocess.run(
                ["uv", "build", "--wheel", "--out-dir", str(dist_dir), str(pkg_dir)],
                cwd=str(ROOT),
                capture_output=True,
                text=True,
                check=False,
            )
            assert b.returncode == 0, f"Wheel build failed for {pkg_dir}:\n{b.stdout}\n{b.stderr}"

        wheels = sorted(dist_dir.glob("*.whl"))
        assert len(wheels) == 2, wheels
        api_whl = next(w for w in wheels if "shipproof_api" in w.name)
        worker_whl = next(w for w in wheels if "shipproof_worker" in w.name)

        with zipfile.ZipFile(api_whl) as zf:
            names = zf.namelist()
            assert any(n.startswith("shipproof_api/domains/health/") for n in names), names
            assert not any(n.startswith("src/") for n in names), names
            assert not any("/tests/" in n for n in names), names

        with zipfile.ZipFile(worker_whl) as zf:
            names = zf.namelist()
            assert any(n.startswith("shipproof_worker/main.py") for n in names), names
            assert not any(n.startswith("src/") for n in names), names
            assert not any("/tests/" in n for n in names), names

        venv_dir = td_path / "clean_venv"
        v = subprocess.run(
            ["uv", "venv", "--python", sys.executable, str(venv_dir)],
            capture_output=True,
            text=True,
            check=False,
        )
        assert v.returncode == 0, v.stderr
        venv_py = str(venv_dir / ("Scripts/python.exe" if os.name == "nt" else "bin/python"))

        inst = subprocess.run(
            ["uv", "pip", "install", "--python", venv_py, str(api_whl), str(worker_whl)],
            capture_output=True,
            text=True,
            check=False,
        )
        assert inst.returncode == 0, f"Wheel install failed:\n{inst.stdout}\n{inst.stderr}"

        check_code = """
import shipproof_api.main, shipproof_api.domains.health.router, shipproof_worker.main
assert 'clean_venv' in shipproof_api.main.__file__, shipproof_api.main.__file__
assert 'clean_venv' in shipproof_worker.main.__file__, shipproof_worker.main.__file__
try:
    import src
    raise AssertionError('Generic src imported')
except ModuleNotFoundError:
    pass
print('ISOLATED_WHEELS_OK')
"""
        chk = _run_external_import(venv_py, check_code)
        assert chk.returncode == 0, f"STDOUT:{chk.stdout}\nSTDERR:{chk.stderr}"
        assert "ISOLATED_WHEELS_OK" in chk.stdout
