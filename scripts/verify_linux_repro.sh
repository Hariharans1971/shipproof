#!/usr/bin/env sh
set -eu

# Run inside isolated Linux container with /src mounted read-only or copied
WORK="/tmp/shipproof-linux-repro"
rm -rf "$WORK"
mkdir -p "$WORK"
cp -a /src/package.json /src/pnpm-lock.yaml /src/pnpm-workspace.yaml /src/pyproject.toml /src/uv.lock /src/turbo.json "$WORK/"
cp -a /src/apps /src/packages /src/tests "$WORK/"

cd "$WORK"

if command -v pnpm >/dev/null 2>&1; then
  echo "=== Linux JS/TS Clean Install & Build ==="
  pnpm install --frozen-lockfile --strict-peer-dependencies
  ls -d node_modules/.pnpm/@esbuild+linux-*
  pnpm --filter @shipproof/contracts test
  pnpm --filter @shipproof/ui test
  pnpm --filter @shipproof/api-client test
  pnpm --filter web test
  pnpm --filter web build
fi

if command -v uv >/dev/null 2>&1; then
  echo "=== Linux Python Clean Install & Isolation ==="
  uv sync --locked --all-packages
  uv run --locked ruff check apps/api/src apps/worker/src tests
  (cd apps/api && ../../.venv/bin/mypy --config-file pyproject.toml src)
  (cd apps/worker && ../../.venv/bin/mypy --config-file pyproject.toml src)
  uv run --locked lint-imports
  if command -v pnpm >/dev/null 2>&1; then
    uv run --locked pytest
  else
    uv run --locked pytest apps/api/src apps/worker/src tests/test_python_isolation.py
  fi
  uv run --locked python -c "
import urllib.request, threading, time, uvicorn
from shipproof_api.main import create_app
app = create_app()
server = uvicorn.Server(uvicorn.Config(app, host='127.0.0.1', port=18000, log_level='error'))
t = threading.Thread(target=server.run, daemon=True)
t.start()
for _ in range(30):
    try:
        with urllib.request.urlopen('http://127.0.0.1:18000/api/v1/health', timeout=2) as r:
            body = r.read().decode()
            print('Linux FastAPI health:', r.status, body)
            assert r.status == 200 and 'shipproof-api' in body
            break
    except Exception:
        time.sleep(0.2)
else:
    raise RuntimeError('Linux FastAPI health check failed')
server.should_exit = True
"
fi
