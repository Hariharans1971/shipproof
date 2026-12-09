# SPEC-001: Evidence Lifecycle — Assurance Graph, Digital Twin, Promise-to-Product & Passport

## 1. Application Assurance Graph & Evidence Freshness
- **Connected Entities:** `Requirement` ↔ `Feature` ↔ `ApplicationComponent` ↔ `RepositoryRevision (SHA)` ↔ `TargetEnvironment` ↔ `TestCase` ↔ `TestRun` ↔ `Finding` ↔ `RemediationProposal` ↔ `ApprovedChange` ↔ `VerificationResult` ↔ `Approval` ↔ `ReleaseCandidate` ↔ `EvidenceArtifact` (private, tenant-scoped object storage).
- **Evidence Validity States:**
  - `Fresh`: Verified on the current revision SHA, requirement revision, and target environment within configured TTL with no conflicting outcomes.
  - `Stale`: Invalidated by a subsequent change to linked source files, config/dependencies, requirement text, or target environment URL (`BR-007`).
  - `Expired`: Exceeded configured time-to-live (TTL) or attestation window (e.g., target ownership attestation or time-bounded exception expired).
  - `Inconclusive`: Execution timed out, target environment was unreachable, or analyzer output was incomplete; never treated as `Fresh` or `Passed`.
  - `Conflicting`: Two or more active evidence sources disagree (e.g., manual QA `Failed` vs. automated check `Passed`); blocks `Ready` until triaged and resolved.
  - `Missing`: No required evidence artifact or test run exists for the linked requirement/component.
- **Invalidation Rules:** Any change to linked source files, config/dependencies, requirement text, or target environment URL transitions dependent evidence to `Stale`. Unknown change impact **never** defaults to `Fresh` (`BR-007`); conservative fallback marks potentially affected nodes `Stale`.

## 2. Application Digital Twin Confidence Levels
- **`Observed`:** Directly parsed from manifests, ASTs, OpenAPI specs, or observed browser/network traces.
- **`Inferred`:** AI-suggested or heuristic component/flow relationship; **never** presented as verified fact (`BR-006`).
- **`User-Confirmed`:** Explicitly reviewed and confirmed by an authorized engineer/PM.

## 3. Promise-to-Product Verification Statuses (7 Canonical States)
1. `Implemented and verified` (requires runtime/test evidence, never code existence alone; `BR-014`)
2. `Partially implemented`
3. `Missing`
4. `Untested`
5. `Inconclusive`
6. `Not applicable with justification` (requires non-empty written rationale; `BR-014`)
7. `Evidence stale`

## 4. Release Readiness Outcomes & Evidence Passport
- **Readiness Outcomes:**
  - `Ready`: All configured gates pass, `0` open Critical/High blockers, `0` conflicting evidence, and all required evidence is `Fresh`. **An AI-generated recommendation alone never establishes `Ready` (`BR-018`).**
  - `Ready with approved exceptions`: Non-critical or time-bounded exceptions approved with rationale, approver, and expiration (`BR-015`).
  - `Not ready`: Open Critical/High blockers or missing critical requirements.
  - `Insufficient evidence`: Any required evidence is `Untested`, `Missing`, `Stale`, `Expired`, `Inconclusive`, or `Conflicting`.
- **Historical Passport Immutability vs. Current Validity:**
  - Every Evidence Passport is an **immutable historical snapshot** bound to `(ReleaseCandidate, SHA, Timestamp)`, stored in private tenant-scoped object storage with a SHA-256 checksum, expiring/revocable share links, and access logs.
  - When later code, requirement, or vulnerability changes invalidate underlying evidence, the earlier Release Passport **remains immutable** as a historical record, while the UI and verification API display a **live validity indicator** (`Current` vs. `Superseded / Underlying Evidence No Longer Current`).
  - **Mandatory Disclaimer:** *"This Evidence Passport summarizes verified assessment scope and outcomes at a point in time; it is not an absolute security, reliability, or legal certification."* (`BR-019`)
