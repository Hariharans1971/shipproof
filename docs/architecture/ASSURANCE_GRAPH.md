# ShipProof — Application Trust Map, Digital Twin & Assurance Graph

**Version:** 0.0.1 (Stage 01)  
**Last Updated:** 2026-12-09

---

## 1. Conceptual Model

ShipProof models every verified application across three interconnected layers:

1. **Application Trust Map (MVP):** Visual, interactive topology (rendered via `@xyflow/react`) showing discovered services, UI routes, API endpoints, databases, third-party integrations, and trust boundaries, overlaid with verification health.
2. **Digital Twin (Pilot):** Behavioral model capturing expected state transitions, auth boundaries, and API contracts vs. observed runtime behavior from QA runs.
3. **Application Assurance Graph (MVP Core → Pilot Full):** Directed property graph stored in PostgreSQL (`tenant_<id>.assurance_nodes` and `tenant_<id>.assurance_edges`) linking:
   - `Requirement` (Promise) → `ArchitectureNode` (Route/Service/UI) → `CodeModule` → `TestCase` (Automated/Manual) → `Finding` → `EvidenceArtifact` (S3 object).

---

## 2. Graph Query Use Cases

- **Promise-to-Product Coverage:** Find all `Requirement` nodes with zero linked `TestCase` or `CodeModule` nodes, or linked to `open` critical `Finding` nodes.
- **Change Impact Intelligence (Pilot):** Given a Git PR diff touching `CodeModule` X, traverse outbound/inbound edges to identify affected `Requirement` and `TestCase` nodes for targeted regression execution.
- **Release-Readiness Gate:** Evaluate graph invariants (e.g., 0 open Critical findings, ≥ X% critical requirements verified with fresh evidence).
