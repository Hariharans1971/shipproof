# MOD-04: Application Discovery

1. **Module ID & Name:** `MOD-04` — Application discovery
2. **Business Objective:** Automatically profile connected repositories and manifests to identify tech stack, routes, APIs, services, dependencies, and entrypoints.
3. **Problems Addressed:** Opaque AI-generated or agency codebases where buyers and reviewers do not know what was actually built.
4. **Target Personas:** Software buyers, founders, architects, developers, security reviewers.
5. **Scope:** Static repo/manifest parsing, framework/route/API/dependency extraction, distinguishing observed vs. inferred components.
6. **Out-of-Scope:** Runtime behavioral state modeling (`MOD-05` Pilot) and active vulnerability exploitation (prohibited).
7. **Core Features:** `MOD-04-FEAT-001` (Stack & manifest profiler), `MOD-04-FEAT-002` (Route, API & entrypoint extractor).
8. **Supporting Features:** `MOD-04-FEAT-003` (Dependency & integration inventory), `MOD-04-FEAT-004` (Confidence tagging: observed vs. inferred).
9. **Stable Feature IDs:** `MOD-04-FEAT-001`–`MOD-04-FEAT-004`.
10. **User Stories:** As a Software Buyer, I want an automated inventory of frameworks, APIs, and third-party dependencies so I understand what I am acquiring.
11. **Functional Requirements:** `SPEC-001-FR-004` — System shall profile connected repositories as untrusted input and tag every discovered element as `Observed`, `Inferred`, or `User-Confirmed`.
12. **Non-Functional Requirements:** `SPEC-001-NFR-006` (Untrusted parsing), `SPEC-001-NFR-001` (Scan latency).
13. **Business Rules:** `BR-006` (Inferred components must never be presented as verified facts).
14. **Required Inputs:** Authorized repository snapshot or archive, branch/commit SHA.
15. **Expected Outputs:** Structured discovery profile JSON, component/dependency list.
16. **User Workflows:** Trigger discovery → Parse manifests/ASTs → Tag confidence → Populate Digital Twin (`MOD-05`).
17. **Conceptual Data Entities:** `DiscoveryRun`, `ApplicationComponent`, `DiscoveredRoute`, `DependencyItem`.
18. **Roles & Permissions:** `Developer`+ can trigger; `Auditor`/`Client Reviewer` read-only on approved summary.
19. **Dependencies:** `MOD-03`, `MOD-30`, `SPEC-015` (Workers), `SPEC-017`.
20. **Failure & Recovery States:** Unsupported language/monorepo partial parse → `partial-data` state listing unparsed paths.
21. **Security Requirements:** Run parsers in isolated non-privileged worker containers; never execute repo `postinstall` scripts.
22. **Privacy Requirements:** Store only structural metadata and necessary excerpts; never expose raw secrets.
23. **Accessibility Requirements:** Screen-reader-friendly component tables and confidence badges.
24. **Acceptance Criteria:** `SPEC-001-AC-MOD04-01` — Discovery accurately extracts routes and dependencies on reference Next.js/FastAPI fixtures without executing untrusted repo scripts.
25. **Verification Methods:** `Pytest` fixture repository suite.
26. **Success Metrics:** ≥ 90% route/dependency extraction accuracy on supported stacks (provisional).
27. **Implementation Spec Mapping:** `SPEC-017`.
28. **Release Mapping:** `v0.2.0`.
29. **Classification:** **MVP** (Earliest Vertical Slice).
30. **Open Questions:** Priority language support order beyond JS/TS and Python.
