#!/usr/bin/env python3
"""Fail-closed downloader and SHA-256 verifier for CI security scanner binaries."""

from __future__ import annotations

import argparse
import hashlib
import hmac
import json
import os
import platform
import re
import shutil
import stat
import sys
import tarfile
import tempfile
import urllib.request
from collections.abc import Callable
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_MANIFEST = ROOT / "scripts/scanner-integrity-manifest.json"
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")

DownloaderFn = Callable[[str, Path], None]


class IntegrityError(RuntimeError):
    """Raised when scanner download, platform check, or SHA-256 verification fails."""


def _default_download(url: str, dst: Path) -> None:
    if not url.startswith("https://"):
        raise IntegrityError(f"Refusing non-HTTPS scanner download URL: {url}")
    req = urllib.request.Request(url, headers={"User-Agent": "shipproof-ci-verifier/1.0"})
    with urllib.request.urlopen(req, timeout=60) as resp:  # noqa: S310
        status = getattr(resp, "status", 200)
        if status != 200:
            raise IntegrityError(f"Download failed with HTTP {status}: {url}")
        with dst.open("wb") as handle:
            shutil.copyfileobj(resp, handle)


def _normalize_platform(system_name: str, machine_name: str) -> str:
    sys_norm = system_name.strip().lower()
    mach_norm = machine_name.strip().lower()
    if sys_norm == "linux" and mach_norm in ("x86_64", "amd64"):
        return "linux_amd64"
    return f"{sys_norm}_{mach_norm}"


def _verify_platform(expected_platform: str, host_platform: tuple[str, str] | None = None) -> None:
    sys_name, mach_name = host_platform or (platform.system(), platform.machine())
    actual = _normalize_platform(sys_name, mach_name)
    allowed = {"linux_amd64"} if expected_platform in ("linux_amd64", "linux_x64") else {expected_platform}
    if actual not in allowed:
        raise IntegrityError(
            f"Unsupported host platform {actual!r} for scanner asset expecting {expected_platform!r}"
        )


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest().lower()


def _extract_verified_tar_member(archive_path: Path, binary_name: str, final_path: Path) -> None:
    with tarfile.open(archive_path, "r:gz") as tar:
        members = [m for m in tar.getmembers() if m.isfile() and Path(m.name).name == binary_name]
        if len(members) != 1:
            raise IntegrityError(
                f"Expected exactly 1 file named {binary_name!r} in {archive_path.name}, found {len(members)}"
            )
        member = members[0]
        if member.issym() or member.islnk() or ".." in Path(member.name).parts:
            raise IntegrityError(f"Unsafe tar member detected: {member.name!r}")
        extracted = tar.extractfile(member)
        if extracted is None:
            raise IntegrityError(f"Unable to read archive member {member.name!r}")
        with extracted, final_path.open("wb") as out:
            shutil.copyfileobj(extracted, out)


def install_verified_scanner(
    tool: str,
    dest_dir: Path,
    manifest_path: Path = DEFAULT_MANIFEST,
    *,
    check_host_platform: bool = True,
    host_platform: tuple[str, str] | None = None,
    downloader: DownloaderFn | None = None,
) -> Path:
    """Download, verify SHA-256, and install a scanner binary; fail closed on any error."""
    if not manifest_path.is_file():
        raise IntegrityError(f"Missing integrity manifest: {manifest_path}")

    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    scanners = data.get("scanners")
    if not isinstance(scanners, dict) or tool not in scanners:
        raise IntegrityError(f"Tool {tool!r} not found in integrity manifest {manifest_path}")

    entry = scanners[tool]
    for field in ("url", "sha256", "archive_type", "binary_name", "platform"):
        val = entry.get(field)
        if not isinstance(val, str) or not val.strip():
            raise IntegrityError(f"Missing required manifest field {field!r} for {tool!r}")

    expected_sha256 = entry["sha256"].strip().lower()
    if not SHA256_RE.match(expected_sha256):
        raise IntegrityError(f"Invalid SHA-256 format for {tool!r}: {expected_sha256!r}")

    if check_host_platform:
        _verify_platform(entry["platform"], host_platform=host_platform)

    dest_dir.mkdir(parents=True, exist_ok=True)
    final_path = dest_dir / entry["binary_name"]
    if final_path.exists():
        final_path.unlink()

    dl_fn = downloader or _default_download
    with tempfile.TemporaryDirectory(dir=dest_dir) as stage_dir:
        staged_path = Path(stage_dir) / entry.get("asset", f"{tool}.download")
        try:
            dl_fn(entry["url"], staged_path)
        except IntegrityError:
            raise
        except Exception as exc:
            raise IntegrityError(f"Failed to download {tool!r} from {entry['url']}: {exc}") from exc

        if not staged_path.is_file() or staged_path.stat().st_size == 0:
            raise IntegrityError(f"Downloaded artifact for {tool!r} is missing or empty")

        actual_sha256 = _sha256_file(staged_path)
        if not hmac.compare_digest(actual_sha256, expected_sha256):
            raise IntegrityError(
                f"SHA-256 mismatch for {tool!r}: expected {expected_sha256}, got {actual_sha256}"
            )

        staged_bin = Path(stage_dir) / f".verified_{entry['binary_name']}"
        archive_type = entry["archive_type"]
        if archive_type == "tar.gz":
            _extract_verified_tar_member(staged_path, entry["binary_name"], staged_bin)
        elif archive_type == "raw":
            shutil.move(str(staged_path), str(staged_bin))
        else:
            raise IntegrityError(f"Unsupported archive_type {archive_type!r} for {tool!r}")

        os.chmod(staged_bin, stat.S_IRWXU | stat.S_IRGRP | stat.S_IXGRP | stat.S_IROTH | stat.S_IXOTH)
        shutil.move(str(staged_bin), str(final_path))

    return final_path


def main() -> int:
    parser = argparse.ArgumentParser(description="Install a SHA-256-verified CI security scanner.")
    parser.add_argument("--tool", required=True, help="Scanner key in scanner-integrity-manifest.json")
    parser.add_argument("--dest", required=True, type=Path, help="Destination directory for verified binary")
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST, help="Path to integrity manifest")
    parser.add_argument(
        "--check-host-platform",
        action="store_true",
        help="Fail closed if host OS/architecture does not match manifest platform",
    )
    args = parser.parse_args()

    try:
        installed = install_verified_scanner(
            args.tool,
            args.dest,
            args.manifest,
            check_host_platform=args.check_host_platform,
        )
    except IntegrityError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    print(f"Verified and installed {args.tool} -> {installed}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
