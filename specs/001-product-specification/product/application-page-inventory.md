# SPEC-001: Authenticated Application Page Inventory (22 Categories)

All 22 authenticated application page categories enforce server-side RBAC, role-specific navigation boundaries (e.g., `Client Reviewer` sees only scoped project acceptance/disclosed findings/Passports; `Platform Administrator` sees only `/admin/...`), responsive layouts, WCAG 2.1/2.2 AA accessibility, and all 6 UI states defined in [`page-states.md`](./page-states.md). Customer workspace routes (`/w/[slug]/...`) are strictly separated from Platform Administration (`/admin/...`).

| # | Category | Route(s) | Authorized Roles | Purpose, Key Actions & Filters |
| :- | :--- | :--- | :--- | :--- |
| 1 | **Account Onboarding** | `/onboarding` | All authenticated | First-time profile & workspace/project setup wizard. |
| 2 | **Workspace Creation** | `/workspaces/new` | All authenticated | Create isolated tenant workspace; slug validation. |
| 3 | **Workspace Switching** | `/workspaces`, switcher modal | All authenticated | Switch active `TenantContext`; search workspaces. |
| 4 | **Project Creation** | `/w/[slug]/projects/new` | Owner, Admin, PM, Dev | Create project & attest target ownership. |
| 5 | **Repository Connection** | `/w/[slug]/projects/[id]/repo` | Owner, Admin, PM, Dev | Connect GitHub/archive; inspect sync health. |
| 6 | **Requirements Upload** | `/w/[slug]/projects/[id]/requirements` | Owner, Admin, PM, Dev, QA | Upload PRD/SOW, review/edit extracted requirements, filter by status. |
| 7 | **Project Dashboard** | `/w/[slug]/projects/[id]` | All project members | Overview of coverage, findings, freshness, readiness verdict. |
| 8 | **Application Discovery** | `/w/[slug]/projects/[id]/discovery` | Dev, QA, Sec, PM, Owner, Admin | Stack, routes, APIs, deps tagged `Observed`/`Inferred`/`Confirmed`. |
| 9 | **Assurance Graph** | `/w/[slug]/projects/[id]/graph` | All project members | Interactive node-graph Trust Map (proposed React Flow) + accessible table fallback; filter stale nodes. |
| 10 | **Assessment Management** | `/w/[slug]/projects/[id]/assessments` | Dev, QA, Sec, PM, Owner, Admin | Trigger/cancel security, quality, QA, and Promise-to-Product runs; search logs. |
| 11 | **Findings** | `/w/[slug]/projects/[id]/findings`, `.../findings/[fid]` | Dev, QA, Sec, Rel Mgr, Owner, Admin (Client: disclosed) | Unified Findings inbox, severity/status/source filters, triage, exception approval. |
| 12 | **Test Management** | `/w/[slug]/projects/[id]/tests` | QA, Dev, PM, Client (Manual) | Automated Playwright suites, Modular Test Packs, Guided Manual QA checklists. |
| 13 | **Remediation Review** | `/w/[slug]/projects/[id]/remediation` | Dev, Sec, Rel Mgr, Owner, Admin | AI guidance (`MOD-14`) & Safe Fix Sandbox (`MOD-15`) diff/approval queue. |
| 14 | **Verification History** | `/w/[slug]/projects/[id]/verifications` | All project members | Independent retest & regression run timeline (`MOD-16`). |
| 15 | **Release Readiness** | `/w/[slug]/projects/[id]/readiness` | Rel Mgr, Owner, Admin (others read) | Evaluate release candidate SHA + env; view blockers; approve gate. |
| 16 | **Evidence Passport** | `/w/[slug]/projects/[id]/passports`, `.../passports/[pid]` | Rel Mgr, Owner, Admin, PM (Client/Auditor: scoped) | Generate, download (JSON/PDF), share, expire, or revoke Passports. |
| 17 | **Client Acceptance** | `/w/[slug]/projects/[id]/acceptance` | Client Reviewer, PM, Owner, Admin | Scoped deliverable/Passport review, comments, change requests, final/conditional sign-off, handover checklist. |
| 18 | **Reports** | `/w/[slug]/reports` | Owner, Admin, PM, Rel Mgr, Auditor | Project & cross-project assurance trends, compliance & cost reports; CSV/JSON/PDF export. |
| 19 | **Notifications** | `/w/[slug]/notifications` | All workspace members | In-app notification feed, read/unread filter, preference links. |
| 20 | **Billing** | `/w/[slug]/billing` | Tenant Owner (Admin read) | 5-tier plan management, usage meters (runs, storage, AI tokens, seats), invoices. |
| 21 | **Settings** | `/w/[slug]/settings/{general,members,ai,integrations,enterprise}` | Owner, Admin, Sec (AI) | Members/RBAC, invitations/revocation, AI ZDR policy, integrations, SSO/SCIM, workspace export/deletion. |
| 22 | **Platform Administration** | `/admin/{tenants,queues,flags,audit}` | **Platform Administrator only** | Strictly isolated operator console (tenant health, async worker queues, feature flags); zero default customer code/artifact access. |
