# Entity-Relationship Diagrams (`platform` & `tenant_<id>`)

## 1. Platform Control-Plane ER (`platform`)
```mermaid
erDiagram
    TENANT ||--o{ MEMBERSHIP : has
    USER ||--o{ MEMBERSHIP : holds
    USER ||--o{ EXTERNAL_IDENTITY : links
    TENANT ||--|| TENANT_SCHEMA_REGISTRY : maps
    TENANT ||--o{ SUBSCRIPTION : subscribes
    TENANT ||--o{ USAGE_RECORD : meters
    TENANT ||--o{ INVITATION : issues
```

## 2. Tenant-Scoped Assurance ER (`tenant_<id>`)
```mermaid
erDiagram
    PROJECT ||--o{ TARGET_ENVIRONMENT : registers
    PROJECT ||--o{ REQUIREMENT : defines
    PROJECT ||--o{ APPLICATION_VERSION : tracks
    PROJECT ||--o{ ASSURANCE_NODE : contains
    ASSURANCE_NODE ||--o{ ASSURANCE_EDGE : links
    APPLICATION_VERSION ||--o{ TEST_RUN : executes
    TEST_RUN ||--o{ FINDING : produces
    FINDING ||--o{ REMEDIATION_PROPOSAL : proposes
    FINDING ||--o{ VERIFICATION_RUN : validates
    APPLICATION_VERSION ||--o{ RELEASE_CANDIDATE : evaluates
    RELEASE_CANDIDATE ||--o{ EVIDENCE_PASSPORT : snapshots
    EVIDENCE_PASSPORT ||--o{ CLIENT_ACCEPTANCE : signs_off
    PROJECT ||--o{ EVIDENCE_ARTIFACT : stores_metadata
```
