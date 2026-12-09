# Application Assurance Graph Architecture (Diagram 11)

**Requirements:** `SPEC-002-AR-014`, `SPEC-002-AR-021` | **Persistence:** PostgreSQL Relational Graph (`tenant_<id>`)

```mermaid
flowchart LR
    Req["Requirement (rev)"] -->|"implements"| Feat["Feature"]
    Feat -->|"maps_to"| Comp["Component / API / Page / Entity"]
    Comp -->|"exists_at"| SHA["RepositoryRevision (SHA)"]
    Feat -->|"verified_by"| TC["TestCase"]
    TC -->|"executes_as"| TR["TestRun (Env + SHA)"]
    TR -->|"produces"| Ev["EvidenceArtifact (SHA-256)"]
    TR -->|"raises"| Find["Finding"]
    Find -->|"addressed_by"| Rem["RemediationProposal"]
    Rem -->|"validated_by"| Ver["VerificationRun (MOD-16)"]
    SHA -->|"evaluated_for"| RC["ReleaseCandidate"]
    RC -->|"gated_by"| App["Approval"]
    RC -->|"snapshots"| Pass["EvidencePassport"]
```

- **Edge Provenance & Freshness:** Every node/edge records `source` (`Observed`, `Inferred`, `User-Confirmed`), `revision_sha`, and `validity` (`Fresh`, `Stale`, `Expired`, `Inconclusive`, `Conflicting`, `Missing`).
- **Stale Invalidation (`BR-007`):** Commits, requirement edits, config changes, or target URL changes traverse `assurance_edges` via recursive CTEs to mark dependent evidence `Stale`; unknown impact conservatively marks linked nodes `Stale`.
- **No Dedicated Graph DB:** Relational tables + GIN/B-tree indexes + CTEs avoid dual-DB sync; benchmarked in `SPEC-006`/`066`.
