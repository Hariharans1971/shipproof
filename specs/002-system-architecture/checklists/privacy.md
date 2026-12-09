# SPEC-002 Privacy Architecture Checklist

- [x] Internal `ai_gateway` enforces endpoint-level ZDR/no-training allowlists and **fails closed** when unverified (`BR-026`).
- [x] Customer repos, PRDs, SARIF files, and LLM outputs treated as untrusted data (`BR-013`).
- [x] Secret detection redacts values immediately (`BR-008`); env var values are never collected.
- [x] Private object storage (`SeaweedFS`/`R2`/`S3`) enforces private buckets, SHA-256 checksums, TTLs, `legal_hold`, and tenant cascade deletion.
- [x] Technical privacy controls explicitly distinguished from GDPR/DPDP/SOC 2 legal compliance (`BR-028`).
