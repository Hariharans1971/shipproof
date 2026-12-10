# SPEC-004: Focused Container & Infrastructure Research

**Date:** `2026-12-10`
**Rule:** Verified official registries and releases only; no floating `:latest` tags.

---

## 1. Selected Container Images & Official Sources

| Service / Runtime | Selected Image & Tag | Official Source / Registry | License | Architecture & Security Notes |
| :--- | :--- | :--- | :--- | :--- |
| **PostgreSQL** | `postgres:17-alpine` | `https://hub.docker.com/_/postgres` | PostgreSQL License (Alpine base MIT/GPL-2.0-only) | Reproducible PG 17 Alpine image; supports `linux/amd64` & `linux/arm64`; `pg_isready` healthcheck built-in. |
| **Valkey** | `valkey/valkey:8-alpine` | `https://hub.docker.com/r/valkey/valkey` | `BSD-3-Clause` | Linux Foundation fork avoiding Redis 7.4+ RSALv2/SSPLv1/AGPLv3; configured with `--requirepass` and `--appendonly yes`. |
| **SeaweedFS** | `chrislusf/seaweedfs:4.57` | `https://github.com/seaweedfs/seaweedfs/releases` (`4.57`, Dec 2026) | `Apache-2.0` | Replaces archived `minio/minio` (`AGPLv3`); `weed mini -dir=/data -s3 -s3.config=/etc/seaweedfs/s3config.json` provides authenticated S3 without anonymous public access. Fallback: `rustfs/rustfs` (`Apache-2.0`) only if SeaweedFS fails S3 auth/persistence checks. |
| **Python + uv (Linux Check)** | `ghcr.io/astral-sh/uv:python3.13-bookworm-slim` | `https://github.com/astral-sh/uv` | `Apache-2.0` / `MIT` + Python `PSF-2.0` | Official Debian Bookworm slim image with `uv` and Python 3.13 preinstalled for isolated Linux wheel & lockfile verification. |
| **Node.js + pnpm (Linux Check)** | `node:24-slim` | `https://hub.docker.com/_/node` | `MIT` (Node.js) | Official Debian slim Node 24 LTS image; `corepack enable pnpm` / `npm i -g pnpm@10.19.0` verifies `pnpm-lock.yaml` and `@esbuild/linux-x64`. |

---

## 2. Host Docker Environment Observed

- **Docker CLI:** `29.9.3` (`C:\Users\harih\AppData\Local\Programs\DockerDesktop\resources\bin\docker.exe`)
- **Docker Compose:** `v5.7.0`
- **Context:** `desktop-linux` (`npipe:////./pipe/dockerDesktopLinuxEngine`)
