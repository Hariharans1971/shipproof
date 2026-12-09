# SPEC-002 Security Architecture Checklist

- [x] Hybrid tenancy (`platform` + `tenant_<id>` + `dedicated_db`) uses `SET LOCAL search_path`, validated schema regex, and `shipproof_app` non-DDL role.
- [x] Schema-per-tenant explicitly documented as not a complete security boundary; `policies.py` enforces 11-role server-side RBAC.
- [x] `Platform Administrator` isolated from customer repos/findings/objects by default (`BR-034`).
- [x] SSRF validation + target ownership attestation (`BR-005`) + isolated worker egress firewalls enforced for active QA.
- [x] Defensive-only assurance posture preserved; zero autonomous exploitation or absolute security guarantees.
