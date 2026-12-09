# SPEC-001 Security & Privacy Checklist

- [x] Defensive-only assurance scope: no autonomous exploitation, no unrestricted live-target testing, no unconditional security guarantees.
- [x] Uploaded PRDs, repo contents, SARIF imports, and LLM responses treated as untrusted data.
- [x] Tenant isolation, backend RBAC, resource-level authz, and private tenant-scoped object storage (proposed `ADR-005`) required across all tenant-scoped modules.
- [x] AI Gateway requires provider-specific and endpoint-specific ZDR/no-training evidence (fail closed).
- [x] Platform administrators do not automatically receive unrestricted access to customer repositories or artifacts.
- [x] Client acceptance and Evidence Passport explicitly distinguished from legal/regulatory certification.
