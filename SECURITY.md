# Security Policy — ShipProof

## Defensive-Only Assurance Commitment

ShipProof is an application trust, assurance, and release-readiness platform governed by [`.specify/memory/constitution.md`](./.specify/memory/constitution.md). We strictly prohibit autonomous exploitation, offensive payload generation, unrestricted live-target testing, or unsupported security guarantees.

## Reporting a Vulnerability

If you discover a security or privacy vulnerability in ShipProof (including cross-tenant isolation issues, authentication/RBAC bypasses, SSRF, or prompt-injection vulnerabilities):

1. **Do NOT open a public GitHub issue.**
2. Report privately to the ShipProof security maintainers with reproduction steps, impact assessment, and affected version/commit.
3. We will acknowledge receipt, investigate, and coordinate remediation.

## Core Security & Privacy References

- [SECURITY_REQUIREMENTS.md](./docs/security/SECURITY_REQUIREMENTS.md)
- [PRIVACY_REQUIREMENTS.md](./docs/security/PRIVACY_REQUIREMENTS.md)
- [THREAT_MODEL.md](./docs/security/THREAT_MODEL.md)
- [MULTI_TENANT_DESIGN.md](./docs/architecture/MULTI_TENANT_DESIGN.md)
