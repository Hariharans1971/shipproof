---
name: defensive-security-review
description: Perform defensive security reviews, threat modeling, and OWASP ASVS/dependency/SSRF checks without offensive exploitation.
---

# Defensive Security Review

## 1. Purpose
Verify defensive security posture, tenant isolation, SSRF protection, untrusted-input boundaries, and OWASP ASVS alignment.

## 2. Inputs
- Threat model (`THREAT_MODEL.md`), PR diffs, SARIF/`pip-audit`/`pnpm audit` outputs.

## 3. Prerequisites
- `SECURITY_REQUIREMENTS.md` and `PRIVACY_REQUIREMENTS.md` reviewed.

## 4. Applicable Specifications
- `SPEC-026`, `SPEC-027`, `SPEC-052`, `SPEC-053`, `SPEC-067`, and all security-sensitive specs.

## 5. Workflow
1. Verify server-side RBAC (`policies.py`), tenant isolation, and input validation (Pydantic/Zod).
2. Check SSRF egress blocks (`169.254.169.254`, RFC1918), file-upload validation, and prompt-injection boundaries.
3. Run `pip-audit`, `pnpm audit`, OSSF Scorecard, and OWASP ASVS checks.

## 6. Restrictions
- Never implement autonomous exploitation, offensive payloads, or unconditional security guarantees.

## 7. Expected Outputs
- Defensive security review findings with evidence and remediation guidance.

## 8. Verification Requirements
- Security tests (`pytest` authz/SSRF/upload) and dependency audits pass.

## 9. Failure Handling
- Block release (`Blocked` verdict) on any unmitigated Critical/High finding.
