# Authorization Architecture (`policies.py`)

**Requirements:** `SPEC-002-AR-007` | **Related Rules:** `BR-001`, `BR-003`, `BR-004`, `BR-031`, `BR-034`

- **Deny-by-Default Enforcement:** Every protected endpoint and worker task calls `policies.py` with `(actor, tenant_context, action, resource)`. User-supplied `tenant_id` or `schema_name` is never trusted without membership verification.
- **Four Permission Scopes:**
  1. **Platform Scope (`/admin/*`):** `Platform Administrator` only (queues, flags, tenant health); **zero** default access to customer repos, findings, or private objects (`BR-034`). Break-glass requires explicit `Tenant Owner` consent + TTL + immutable audit log.
  2. **Tenant Scope (`/w/[slug]/*`):** `Tenant Owner` (billing mutations, workspace deletion/export, break-glass consent), `Tenant Admin` (invites, settings, billing read).
  3. **Project Scope (`/w/[slug]/projects/[id]/*`):** `Project Manager`, `Developer`, `QA Engineer`, `Security Reviewer`, `Release Manager`, `Auditor`, `Viewer`.
  4. **Resource Scope:** `Client Reviewer` (`is_billable_seat = false`) restricted to invited project, disclosed findings, shared Passports, and acceptance verdicts (`BR-004`, `BR-020`).
- **Multi-Role & Explicit Deny:** Users holding multiple roles receive the union of allowed actions, except explicit denies (e.g., `Platform Admin` blocked from customer data; non-`Client Reviewer` blocked from submitting client acceptance verdicts).
