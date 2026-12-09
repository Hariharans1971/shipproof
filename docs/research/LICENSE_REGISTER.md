# ShipProof — Open-Source License Register

**Research Date:** 2026-12-09  
**Purpose:** Track open-source licenses across all approved dependencies and reference projects to ensure commercial SaaS compliance.

---

## 1. Approved Stack & Tooling Licenses

| Component | License | Category | Commercial SaaS Obligation | Status |
| :--- | :--- | :--- | :--- | :--- |
| **Next.js, React, Tailwind CSS, shadcn/ui, Lucide, TanStack Query, Zod, React Hook Form, Recharts, Vitest** | MIT | Permissive | Retain copyright/license notices in distributions. | **Approved** |
| **React Flow (`@xyflow/react`)** | MIT (core) | Permissive | Core library is MIT; do not use Pro-licensed examples without a Pro license. | **Approved (Core)** |
| **Turborepo, pnpm** | MIT | Permissive | Build/dev tooling only. | **Approved** |
| **FastAPI, Pydantic, Pydantic AI, SQLAlchemy, Alembic, Pytest, Ruff, Mypy, LiteLLM (core), Langfuse (OSS)** | MIT | Permissive | Retain copyright/license notices. Avoid LiteLLM commercial-only enterprise features. | **Approved** |
| **uv** | Apache-2.0 OR MIT | Permissive | Dev/build tooling only. | **Approved** |
| **Celery** | BSD-3-Clause | Permissive | Retain copyright/license notice & disclaimer. | **Approved** |
| **Playwright, Lighthouse, OSSF Scorecard, pip-audit** | Apache-2.0 | Permissive | Retain copyright/license/NOTICE files; patent grant included. | **Approved** |
| **Psycopg 3 (`psycopg`)** | LGPL-3.0-only | Weak Copyleft | Use as an unmodified dynamically imported Python package; do not statically bundle or modify source without LGPL compliance. | **Approved (Unmodified Dep)** |
| **axe-core** | MPL-2.0 | File-level Copyleft | Use as an unmodified npm package; any modifications to `axe-core` files themselves must remain MPL-2.0. | **Approved (Unmodified Dep)** |
| **OWASP ASVS** | CC BY-SA 4.0 | ShareAlike (Docs/Standard) | Attribution required when referencing ASVS text/IDs; ShareAlike applies to derivative versions of the standard document itself. | **Approved (With Attribution)** |
| **PostgreSQL** | PostgreSQL License | Permissive | Permissive BSD/MIT-like license. | **Approved** |
| **Valkey** | BSD-3-Clause | Permissive | Linux Foundation governance; wire-compatible with Redis 7.2. | **Approved (Preferred)** |
| **Redis** | BSD-3-Clause (≤7.2.4) / RSALv2+SSPLv1 (7.4–7.8) / Tri-license incl. AGPLv3 (8.0+) | Source-Available / Copyleft | Avoid 7.4–7.8 source-available; 8.0+ requires AGPLv3 or commercial license. Prefer **Valkey**. | **Conditional (Prefer Valkey)** |
| **SeaweedFS / RustFS** | Apache-2.0 | Permissive | Recommended self-hosted/local S3-compatible object storage engines. | **Approved** |
| **Garage** | AGPLv3 | Strong Copyleft | Network copyleft; avoid unless legal approves unmodified internal service use. | **Conditional** |
| **MinIO (Community)** | AGPLv3 | Strong Copyleft | **Archived upstream in 2026**; do not adopt for new deployments. | **Deprecated / Avoid** |

---

## 2. Prohibited / Reference-Only Licenses

| Project / License | License | Rule |
| :--- | :--- | :--- |
| **`calcom/cal.com`** | **AGPL-3.0** | **DO NOT COPY** code into ShipProof. Reference architectural patterns only. |
| **GPL / AGPL / SSPL dependencies** | Strong Copyleft | Prohibited in ShipProof proprietary backend/frontend source without explicit legal review. |
