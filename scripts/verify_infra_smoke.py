#!/usr/bin/env python3
"""Smoke-test local Docker Compose infrastructure (PostgreSQL, Valkey, SeaweedFS S3)."""

from __future__ import annotations

import datetime as dt
import hashlib
import hmac
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _load_env_defaults() -> dict[str, str]:
    env_file = ROOT / ".env"
    if not env_file.is_file():
        env_file = ROOT / ".env.example"
    vals: dict[str, str] = {}
    if env_file.is_file():
        for line in env_file.read_text(encoding="utf-8").splitlines():
            s = line.strip()
            if not s or s.startswith("#") or "=" not in s:
                continue
            k, v = s.split("=", 1)
            vals[k.strip()] = v.strip()
    for k in list(vals):
        if k in os.environ:
            vals[k] = os.environ[k]
    return vals


def _run(cmd: list[str], check: bool = True) -> subprocess.CompletedProcess[str]:
    res = subprocess.run(cmd, cwd=str(ROOT), capture_output=True, text=True, check=False)
    if check and res.returncode != 0:
        raise RuntimeError(f"Command failed ({res.returncode}): {' '.join(cmd)}\n{res.stdout}\n{res.stderr}")
    return res


def _sigv4_request(
    method: str,
    endpoint: str,
    path: str,
    access_key: str,
    secret_key: str,
    region: str,
    body: bytes = b"",
) -> tuple[int, bytes]:
    now = dt.datetime.now(dt.timezone.utc)
    amz_date = now.strftime("%Y%m%dT%H%M%SZ")
    date_stamp = now.strftime("%Y%m%d")
    payload_hash = hashlib.sha256(body).hexdigest()
    host = endpoint.replace("http://", "").replace("https://", "").split("/")[0]
    canonical_headers = f"host:{host}\nx-amz-content-sha256:{payload_hash}\nx-amz-date:{amz_date}\n"
    signed_headers = "host;x-amz-content-sha256;x-amz-date"
    canonical_request = f"{method}\n{path}\n\n{canonical_headers}\n{signed_headers}\n{payload_hash}"
    scope = f"{date_stamp}/{region}/s3/aws4_request"
    string_to_sign = (
        f"AWS4-HMAC-SHA256\n{amz_date}\n{scope}\n"
        f"{hashlib.sha256(canonical_request.encode('utf-8')).hexdigest()}"
    )

    def _sign(key: bytes, msg: str) -> bytes:
        return hmac.new(key, msg.encode("utf-8"), hashlib.sha256).digest()

    k_date = _sign(f"AWS4{secret_key}".encode("utf-8"), date_stamp)
    k_region = _sign(k_date, region)
    k_service = _sign(k_region, "s3")
    k_signing = _sign(k_service, "aws4_request")
    signature = hmac.new(k_signing, string_to_sign.encode("utf-8"), hashlib.sha256).hexdigest()
    auth = f"AWS4-HMAC-SHA256 Credential={access_key}/{scope}, SignedHeaders={signed_headers}, Signature={signature}"

    req = urllib.request.Request(
        f"{endpoint.rstrip('/')}{path}",
        data=body if method in {"PUT", "POST"} else None,
        method=method,
        headers={
            "Host": host,
            "x-amz-content-sha256": payload_hash,
            "x-amz-date": amz_date,
            "Authorization": auth,
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            return resp.status, resp.read()
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read()


def _wait_healthy(service: str, timeout_s: int = 60) -> None:
    deadline = time.time() + timeout_s
    while time.time() < deadline:
        res = _run(["docker", "compose", "ps", "--format", "{{.Service}} {{.Health}}"], check=False)
        for line in res.stdout.splitlines():
            parts = line.strip().split()
            if len(parts) >= 2 and parts[0] == service and parts[1] == "healthy":
                return
        time.sleep(2)
    raise RuntimeError(f"Timed out waiting for {service} to become healthy")


def verify_loopback_ports(env: dict[str, str]) -> None:
    expected = {
        ("postgres", "5432"): f"127.0.0.1:{env.get('POSTGRES_PORT', '15432')}",
        ("valkey", "6379"): f"127.0.0.1:{env.get('VALKEY_PORT', '6379')}",
        ("seaweedfs", "8333"): f"127.0.0.1:{env.get('S3_PORT', '8333')}",
    }
    for (svc, cport), target in expected.items():
        bound = _run(["docker", "compose", "port", svc, cport]).stdout.strip()
        assert bound == target, f"Port binding mismatch for {svc}:{cport}: {bound!r} != {target!r}"
    print(f"PASS: Loopback port bindings verified ({', '.join(expected.values())})")


def verify_postgres(env: dict[str, str]) -> None:
    user = env.get("POSTGRES_USER", "shipproof")
    db = env.get("POSTGRES_DB", "shipproof")
    token = f"smoke-{uuid.uuid4().hex[:12]}"
    _run(["docker", "compose", "exec", "-T", "postgres", "pg_isready", "-U", user, "-d", db])
    _run(
        [
            "docker",
            "compose",
            "exec",
            "-T",
            "postgres",
            "psql",
            "-U",
            user,
            "-d",
            db,
            "-c",
            "CREATE TABLE IF NOT EXISTS _shipproof_smoke (id TEXT PRIMARY KEY);"
            f"INSERT INTO _shipproof_smoke(id) VALUES ('{token}');",
        ]
    )
    _run(["docker", "compose", "restart", "postgres"])
    _wait_healthy("postgres")
    out = _run(
        [
            "docker",
            "compose",
            "exec",
            "-T",
            "postgres",
            "psql",
            "-U",
            user,
            "-d",
            db,
            "-t",
            "-A",
            "-c",
            f"SELECT id FROM _shipproof_smoke WHERE id = '{token}';",
        ]
    ).stdout.strip()
    assert out == token, f"Postgres persistence mismatch: {out!r} != {token!r}"
    _run(
        [
            "docker",
            "compose",
            "exec",
            "-T",
            "postgres",
            "psql",
            "-U",
            user,
            "-d",
            db,
            "-c",
            "DROP TABLE IF EXISTS _shipproof_smoke;",
        ]
    )
    print("PASS: PostgreSQL connection, auth, and restart persistence")


def verify_valkey(env: dict[str, str]) -> None:
    pw = env.get("VALKEY_PASSWORD", "shipproof_valkey_local_pw")
    key = f"shipproof:smoke:{uuid.uuid4().hex[:8]}"
    val = f"ok-{uuid.uuid4().hex[:8]}"

    unauth = _run(["docker", "compose", "exec", "-T", "valkey", "valkey-cli", "PING"], check=False)
    assert "NOAUTH" in (unauth.stdout + unauth.stderr), f"Expected NOAUTH on unauthenticated Valkey PING: {unauth.stdout}"

    _run(["docker", "compose", "exec", "-T", "valkey", "valkey-cli", "-a", pw, "--no-auth-warning", "SET", key, val])
    _run(["docker", "compose", "restart", "valkey"])
    _wait_healthy("valkey")
    got = _run(
        ["docker", "compose", "exec", "-T", "valkey", "valkey-cli", "-a", pw, "--no-auth-warning", "GET", key]
    ).stdout.strip()
    assert got == val, f"Valkey persistence mismatch: {got!r} != {val!r}"
    _run(["docker", "compose", "exec", "-T", "valkey", "valkey-cli", "-a", pw, "--no-auth-warning", "DEL", key])
    print("PASS: Valkey NOAUTH enforcement, authenticated SET/GET, and restart persistence")


def verify_seaweedfs(env: dict[str, str]) -> None:
    s3_port = env.get("S3_PORT", "8333")
    endpoint = env.get("S3_ENDPOINT_URL", f"http://127.0.0.1:{s3_port}")
    region = env.get("S3_REGION", "us-east-1")
    ak = env.get("S3_ACCESS_KEY_ID", "shipproof_local_s3_access")
    sk = env.get("S3_SECRET_ACCESS_KEY", "shipproof_local_s3_secret")
    bucket = f"shipproof-smoke-{uuid.uuid4().hex[:8]}"
    obj_key = "synthetic/hello.txt"
    payload = f"shipproof-synthetic-evidence-{uuid.uuid4().hex}".encode("utf-8")
    expected_sha = hashlib.sha256(payload).hexdigest()

    st, _ = _sigv4_request("PUT", endpoint, f"/{bucket}", ak, sk, region)
    assert st in {200, 204}, f"Bucket create failed: HTTP {st}"

    st, _ = _sigv4_request("PUT", endpoint, f"/{bucket}/{obj_key}", ak, sk, region, body=payload)
    assert st in {200, 201}, f"Object upload failed: HTTP {st}"

    # Verify anonymous access is denied
    anon_req = urllib.request.Request(f"{endpoint.rstrip('/')}/{bucket}/{obj_key}", method="GET")
    try:
        with urllib.request.urlopen(anon_req, timeout=5) as resp:
            raise AssertionError(f"Expected anonymous denial, got HTTP {resp.status}")
    except urllib.error.HTTPError as exc:
        assert exc.code in {401, 403}, f"Expected 401/403 for anonymous GET, got HTTP {exc.code}"

    st, data = _sigv4_request("GET", endpoint, f"/{bucket}/{obj_key}", ak, sk, region)
    assert st == 200 and hashlib.sha256(data).hexdigest() == expected_sha, f"Download SHA mismatch ({st})"

    _run(["docker", "compose", "restart", "seaweedfs"])
    _wait_healthy("seaweedfs")

    last_exc: Exception | None = None
    st, data2 = 0, b""
    for _ in range(10):
        try:
            st, data2 = _sigv4_request("GET", endpoint, f"/{bucket}/{obj_key}", ak, sk, region)
            break
        except Exception as exc:
            last_exc = exc
            time.sleep(1)
    else:
        raise RuntimeError(f"SeaweedFS S3 not reachable after restart: {last_exc}") from last_exc
    assert st == 200 and hashlib.sha256(data2).hexdigest() == expected_sha, f"Restart persistence mismatch ({st})"

    st, _ = _sigv4_request("DELETE", endpoint, f"/{bucket}/{obj_key}", ak, sk, region)
    assert st in {200, 204}, f"Object delete failed: HTTP {st}"
    st, _ = _sigv4_request("DELETE", endpoint, f"/{bucket}", ak, sk, region)
    assert st in {200, 204}, f"Bucket delete failed: HTTP {st}"
    print("PASS: SeaweedFS S3 auth, anonymous denial, SHA-256 upload/download, delete, and restart persistence")


def main() -> int:
    env = _load_env_defaults()
    _run(["docker", "compose", "config", "--quiet"])
    for svc in ("postgres", "valkey", "seaweedfs"):
        _wait_healthy(svc)
    verify_loopback_ports(env)
    verify_postgres(env)
    verify_valkey(env)
    verify_seaweedfs(env)
    print("All local Docker infrastructure smoke tests passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
