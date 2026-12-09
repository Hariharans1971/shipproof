# ShipProof — Engineering & Security Risk Register

**Version:** 0.0.1 (Stage 01)  
**Last Updated:** 2026-12-09

---

| Risk ID | Risk Description | Likelihood | Impact | Mitigation Strategy | Owner |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RISK-01** | Cross-tenant data exposure via `search_path` or missing RBAC check | Low | Critical | `SET LOCAL search_path`, `policies.py` enforcement, automated cross-tenant CI test suite | SaaS / Security Architect |
| **RISK-02** | Indirect prompt injection skewing Promise-to-Product or finding severity | High | High | Deterministic static/QA checks override AI opinions; structured Pydantic outputs; human review | AI / Security Engineer |
| **RISK-03** | Unbounded LLM or Playwright worker costs eroding SaaS margins | Medium | High | Tiered model routing, per-tenant token/run quotas, caching, worker timeouts | Product / FinOps |
| **RISK-04** | Alembic schema migration failure across hundreds of tenant schemas | Medium | High | `platform.tenant_schemas` lock & status tracking, read-only fallback for failed tenants, idempotent scripts | DB Architect |
| **RISK-05** | Clerk outage or pricing change impacting auth | Low | High | Abstract auth behind `AuthProvider` interface; maintain internal `platform.users` & RBAC | Security Architect |
| **RISK-06** | Redis / Valkey or LGPL/MPL license compliance drift | Low | Medium | Prefer Valkey (BSD-3-Clause); keep `psycopg` (LGPL-3.0) and `axe-core` (MPL-2.0) unmodified; CI license check | DevSecOps / Legal |
| **RISK-07** | False sense of security ("unconditional guarantee" misinterpretation) | Medium | High | Explicit scope, timestamp, and limitation disclaimers on every Trust Evidence Passport | Product / Legal |
