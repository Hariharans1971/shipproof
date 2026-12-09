# Conceptual Entity Inventory (`platform` + `tenant_<id>`)

**Requirements:** `SPEC-002-AR-005`, `SPEC-002-AR-021`

## 1. Platform Schema Entities (`14` Groups)
`User`, `ExternalIdentity`, `Tenant`, `Workspace`, `Membership`, `Role`, `Permission`, `Invitation`, `Subscription`, `Entitlement`, `UsageRecord`, `TenantSchemaRegistry`, `MigrationStatus`, `PlatformAuditEvent`.

## 2. Tenant-Scoped Schema Entities (`23` Groups)
`Project`, `Application`, `RepositoryConnection`, `ApplicationVersion`, `TargetEnvironment`, `Requirement`, `Feature`, `Component`, `AssuranceNode`, `AssuranceEdge`, `Assessment`, `TestDefinition`, `TestRun`, `Finding`, `RemediationProposal`, `VerificationRun`, `EvidenceArtifact` (`storage_objects`), `ReleaseCandidate`, `EvidencePassport`, `Approval`, `ClientAcceptanceRecord`, `HandoverRecord`, `MonitoringEvent`, `Notification`, `Report`.

*(Every conceptual entity maps to ownership, identity, lifecycle, retention, and indexing rules in [`data-dictionary.md`](./data-dictionary.md).)*
