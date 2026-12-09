# SPEC-001: Role-Permission Matrix (11 Conceptual Roles)

**Default Rule:** Least privilege (`deny by default`). Users may hold multiple roles; workspace-level and project-level scopes are enforced server-side. `Platform Administrator` does **not** automatically receive access to customer repositories, findings, or private S3 artifacts (`BR-034`).

| Capability / Action | Platform Admin | Tenant Owner | Tenant Admin | Project Mgr | Developer | QA Eng | Security Reviewer | Release Mgr | Client Reviewer | Auditor | Viewer |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Platform ops, queues & flags** | **Allow** | Deny | Deny | Deny | Deny | Deny | Deny | Deny | Deny | Deny | Deny |
| **Billing & subscription mutations** | Deny | **Allow** | Read | Deny | Deny | Deny | Deny | Deny | Deny | Deny | Deny |
| **Workspace deletion / export** | Deny | **Allow** | Deny | Deny | Deny | Deny | Deny | Deny | Deny | Deny | Deny |
| **Invite/revoke workspace members** | Deny | **Allow** | **Allow** | Deny | Deny | Deny | Deny | Deny | Deny | Deny | Deny |
| **Create/edit projects & env attestations** | Deny | **Allow** | **Allow** | **Allow** | **Allow** | Read | Read | Read | Deny | Read | Read |
| **Connect repos & integrations** | Deny | **Allow** | **Allow** | Scoped | Scoped | Read | Read | Read | Deny | Read | Read |
| **Upload/edit requirements (`MOD-11`)** | Deny | **Allow** | **Allow** | **Allow** | Scoped | Scoped | Read | Read | Comment | Read | Read |
| **Trigger discovery & functional QA** | Deny | **Allow** | **Allow** | **Allow** | **Allow** | **Allow** | **Allow** | Read | Deny | Read | Read |
| **Execute Manual QA (`MOD-09`)** | Deny | **Allow** | **Allow** | **Allow** | **Allow** | **Allow** | **Allow** | Read | **Scoped** | Read | Read |
| **Triage findings (`MOD-13`)** | Deny | **Allow** | **Allow** | Scoped | **Allow** | **Allow** | **Allow** | Read | Disclosed | Read | Read |
| **Approve exceptions & release gates** | Deny | **Allow** | **Allow** | Deny | Deny | Deny | Security | **Allow** | Deny | Read | Deny |
| **Approve Safe Fix Sandbox PRs** | Deny | **Allow** | **Allow** | Deny | **Allow** | Deny | **Allow** | **Allow** | Deny | Deny | Deny |
| **Generate/share Evidence Passport** | Deny | **Allow** | **Allow** | **Allow** | Read | Read | Read | **Allow** | Scoped DL | Scoped DL | Read |
| **Submit Client Acceptance verdict** | Deny | Deny | Deny | Deny | Deny | Deny | Deny | Deny | **Scoped** | Deny | Deny |
| **Configure AI ZDR & Enterprise SSO** | Deny | **Allow** | **Allow** | Deny | Deny | Deny | **Allow** | Deny | Deny | Read | Deny |
| **Customer repo/S3 artifact access** | **Consent+Audit** | **Allow** | **Allow** | Scoped | Scoped | Scoped | Scoped | Scoped | Scoped | Scoped | Scoped |

*(Invitation, expiration, membership removal, role changes, and revocation all emit immutable audit logs.)*
