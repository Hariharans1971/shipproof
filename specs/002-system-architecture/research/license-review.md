# SPEC-002 Phase A: Open-Source License & Commercial Compliance Review

**Research Date:** `2026-12-09` | **Constitution Principle 24:** Avoid AGPL/SSPL in ShipProof proprietary source.

| Package / Project | Verified License | Category | Commercial SaaS Obligation & ShipProof Boundary |
| :--- | :--- | :--- | :--- |
| **Turborepo, pnpm, Next.js, React, Tailwind, shadcn/ui, Lucide, TanStack, RHF, Zod, Recharts, Vitest, @xyflow/react (core)** | `MIT` | Permissive | Retain copyright/license notices. Do not use `@xyflow/react` Pro-only examples without a Pro subscription. |
| **FastAPI, Pydantic, Pydantic AI, SQLAlchemy, Alembic, Pytest, Ruff, Mypy, Structlog, HTTPX, LiteLLM (core), Langfuse (core)** | `MIT` | Permissive | Retain notices. Exclude LiteLLM commercial proxy features and Langfuse `ee/` enterprise directories. |
| **uv** | `Apache-2.0 OR MIT` | Dual Permissive | Dev/CI build tooling only. |
| **Playwright, Lighthouse, OpenTelemetry Python, OpenSSF Scorecard, pip-audit, SeaweedFS (core), RustFS** | `Apache-2.0` | Permissive + Patent Grant | Retain `LICENSE` and `NOTICE` attributions in distributions. |
| **Celery, Valkey** | `BSD-3-Clause` | Permissive | Retain copyright notice and disclaimer. |
| **PostgreSQL** | `PostgreSQL License` | Permissive | Standard permissive database license. |
| **Psycopg 3 (`psycopg`)** | `LGPL-3.0-only` | Weak Copyleft | **Approved unmodified:** Dynamically imported Python package only; never statically bundle or modify `psycopg` source. |
| **axe-core (`dequelabs/axe-core`)** | `MPL-2.0` | File-level Copyleft | **Approved unmodified:** Use as unmodified npm package; any edits to `axe-core` files themselves would be MPL-2.0. |
| **OWASP ASVS (`v5.0.0`)** | `CC BY-SA 4.0` | ShareAlike (Docs) | Attribute OWASP ASVS when referencing control IDs/text; ShareAlike applies only to derivative versions of the ASVS standard. |
| **Sentry (`getsentry/sentry`)** | `BSL/FSL` (server); `MIT` (SDKs) | Source-Available | Use MIT client SDKs (`sentry-sdk`, `@sentry/nextjs`) with managed Sentry SaaS or OTel-native stack; do not redistribute Sentry server. |
| **Redis (7.4–7.8 / 8.0+)** | `RSALv2/SSPLv1` / `AGPLv3` | Source-Available / Copyleft | **Avoid for self-hosted:** Prefer **Valkey (`BSD-3-Clause`)** to eliminate SSPL/AGPL friction. |
| **Garage** | `AGPLv3` | Strong Copyleft | **Avoid:** Network copyleft; prefer Apache-2.0 `SeaweedFS` or `RustFS`. |
| **MinIO (Community)** | `AGPLv3` | Strong Copyleft (Archived) | **Prohibited:** Archived upstream in early 2026 + AGPLv3. |
| **`calcom/cal.com`** | `AGPL-3.0` | Strong Copyleft | **Reference-only:** Never copy source code into ShipProof. |
