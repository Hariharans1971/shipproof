# MOD-34: Platform Administration

1. **Module ID & Name:** `MOD-34` — Platform administration
2. **Business Objective:** Equip ShipProof operators with tenant lifecycle visibility, worker queue health, feature flags, abuse prevention, and support tooling without granting unrestricted access to customer IP.
3. **Problems Addressed:** Operational blind spots on failing workers, stuck migrations, or platform abuse.
4. **Target Personas:** Platform administrators (ShipProof operators).
5. **Scope:** Tenant health registry, Celery queue/worker monitoring, feature flags, rate-limit/abuse controls, support diagnostics.
6. **Out-of-Scope:** Unrestricted browsing of customer source code, PRDs, or private S3 artifacts.
7. **Core Features:** `MOD-34-FEAT-001` (Tenant health & migration status console), `MOD-34-FEAT-002` (Worker queue, feature flag & abuse control panel).
8. **Supporting Features:** `MOD-34-FEAT-003` (Audited break-glass support workflow).
9. **Stable Feature IDs:** `MOD-34-FEAT-001`–`MOD-34-FEAT-003`.
10. **User Stories:** As a Platform Administrator, I want to monitor tenant schema migration status and worker queues without accessing private customer code or Passports.
11. **Functional Requirements:** `SPEC-001-FR-034` — System shall isolate platform administration from customer tenant data and require explicit customer consent + audit logging for any support access.
12. **Non-Functional Requirements:** `SPEC-001-NFR-006` (Least privilege), `SPEC-001-NFR-016` (Auditability).
13. **Business Rules:** `BR-034` (`Platform Administrator` role must not automatically grant read access to customer repositories, findings, or private object-storage artifacts).
14. **Required Inputs:** Platform telemetry, tenant status metadata, feature flag toggles.
15. **Expected Outputs:** Operator dashboard, flag updates, immutable operator audit log.
16. **User Workflows:** Inspect queue/tenant health → Toggle feature flag or suspend abusive tenant → Audit log recorded.
17. **Conceptual Data Entities:** `PlatformTenantSummary`, `FeatureFlag`, `OperatorAuditLog`.
18. **Roles & Permissions:** `Platform Administrator` only; strictly separated from customer workspace UI (`MOD-02`).
19. **Dependencies:** `SPEC-007`, `SPEC-009`, `SPEC-058`.
20. **Failure & Recovery States:** Failed tenant migration → isolate tenant in read-only mode without affecting healthy tenants.
21. **Security Requirements:** MFA-enforced operator auth, immutable audit logs, zero default tenant-data access.
22. **Privacy Requirements:** Operator views show anonymized IDs and aggregate counts only.
23. **Accessibility Requirements:** Accessible operator console tables.
24. **Acceptance Criteria:** `SPEC-001-AC-MOD34-01` — `Platform Administrator` token is denied (`403`) when requesting customer repo/artifact endpoints without explicit consent.
25. **Verification Methods:** `Pytest` privilege-separation tests.
26. **Success Metrics:** Mean time to detect/resolve worker or migration incidents.
27. **Implementation Spec Mapping:** `SPEC-058`.
28. **Release Mapping:** `v0.8.0`.
29. **Classification:** **Beta**.
30. **Open Questions:** Break-glass customer support consent expiration duration.
