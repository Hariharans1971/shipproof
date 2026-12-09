#!/usr/bin/env python3
"""Verify SPEC-002 System Architecture completeness, 122-FR/16-NFR traceability, ADR status, and invariants."""

from __future__ import annotations

import re
import sys
from pathlib import Path

from verify_spec_001 import validate_spec_001

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_CORE = [
    "spec.md", "research.md", "plan.md", "tasks.md", "data-model.md",
    "quickstart.md", "acceptance-criteria.md", "decisions.md", "verification.md",
]
REQUIRED_ARCH = [
    "system-context.md", "container-architecture.md", "component-architecture.md",
    "architecture-requirements.md", "frontend-architecture.md", "backend-architecture.md",
    "module-boundaries.md", "monorepo-architecture.md", "database-architecture.md",
    "multi-tenant-architecture.md", "authentication-architecture.md", "authorization-architecture.md",
    "api-architecture.md", "object-storage-architecture.md", "worker-architecture.md",
    "ai-gateway-architecture.md", "assurance-graph-architecture.md", "assessment-architecture.md",
    "findings-and-verification.md", "release-and-evidence.md", "client-acceptance-and-handover.md",
    "commercial-architecture.md", "privacy-architecture.md", "observability-architecture.md",
    "deployment-architecture.md", "backup-and-recovery.md", "testing-architecture.md",
    "ci-quality-architecture.md",
]
REQUIRED_SUPPORT = [
    "contracts/api-conventions.md", "contracts/api-endpoint-inventory.md",
    "contracts/event-contracts.md", "contracts/error-contracts.md",
    "data/entity-inventory.md", "data/data-dictionary.md",
    "data/entity-relationships.md", "data/data-lifecycle.md",
    "traceability/requirement-architecture-matrix.md",
    "traceability/fr-individual-traceability.md",
    "traceability/module-architecture-matrix.md",
    "traceability/downstream-specification-matrix.md",
    "audit/phase-d-ratification-report.md", "audit/architecture-baseline.md",
    "audit/phase-d-decision-docket.md",
    "checklists/research-completeness.md", "checklists/architecture-completeness.md",
    "checklists/security.md", "checklists/privacy.md", "checklists/testing.md",
]


def _expand_spec_range(raw: str) -> list[str]:
    refs = re.findall(r"SPEC-\d{3}", raw)
    for rm in re.finditer(r"SPEC-(\d{3})[`\s]*[–-][`\s]*(?:SPEC-)?(\d{3})", raw):
        for n in range(int(rm.group(1)), int(rm.group(2)) + 1):
            s = f"SPEC-{n:03d}"
            if s not in refs:
                refs.append(s)
    return refs


def validate_spec_002(root: Path = ROOT) -> tuple[list[str], dict[str, int]]:
    errors: list[str] = []
    spec2 = root / "specs/002-system-architecture"

    # 0. Preserve SPEC-001 approved product invariants
    s1_errors, s1_counts = validate_spec_001(root)
    if s1_errors:
        errors.extend([f"SPEC-001 invariant error: {e}" for e in s1_errors])
    if s1_counts.get("features") != 122 or s1_counts.get("frs") != 122 or s1_counts.get("nfrs") != 16:
        errors.append(f"SPEC-001 invariant drift: {s1_counts}")

    # 1. Required deliverables
    for rel in REQUIRED_CORE + [f"architecture/{x}" for x in REQUIRED_ARCH] + REQUIRED_SUPPORT:
        if not (spec2 / rel).is_file():
            errors.append(f"Missing SPEC-002 deliverable: {rel}")

    # 2. Line-length, links, and Mermaid diagrams
    link_re = re.compile(r"\[[^\]]+\]\((\.\.?/[^)#\s]+|\./[^)#\s]+)(?:#[^)\s]+)?\)")
    md_files = sorted(spec2.rglob("*.md"))
    mermaid_count = 0
    for p in md_files:
        text = p.read_text(encoding="utf-8")
        if len(text.splitlines()) >= 1000:
            errors.append(f"Oversized SPEC-002 file (>=1000 lines): {p.relative_to(root)}")
        mermaid_count += len(re.findall(r"^```mermaid\b", text, re.M))
        for m in link_re.finditer(text):
            if not (p.parent / m.group(1)).resolve().exists():
                errors.append(f"Broken link in {p.relative_to(root)}: {m.group(1)}")

    # 3. Unique SPEC-002-AR-XXX & SPEC-002-AC-XXX + AR->AC coverage
    ar_path = spec2 / "architecture/architecture-requirements.md"
    ar_text = ar_path.read_text(encoding="utf-8") if ar_path.is_file() else ""
    ar_rows = re.findall(r"^\|\s*`(SPEC-002-AR-\d{3})`([^\n]+)", ar_text, re.M)
    ar_ids = [r[0] for r in ar_rows]
    if len(ar_ids) != len(set(ar_ids)):
        errors.append("Duplicate SPEC-002-AR-XXX IDs in architecture-requirements.md")
    if len(set(ar_ids)) < 25:
        errors.append(f"Expected >= 25 architecture requirements, found {len(set(ar_ids))}")

    ac_path = spec2 / "acceptance-criteria.md"
    ac_text = ac_path.read_text(encoding="utf-8") if ac_path.is_file() else ""
    ac_ids = re.findall(r"^\|\s*`(SPEC-002-AC-\d{3})`", ac_text, re.M)
    if len(ac_ids) != len(set(ac_ids)):
        errors.append("Duplicate SPEC-002-AC-XXX IDs in acceptance-criteria.md")
    if len(set(ac_ids)) < 20:
        errors.append(f"Expected >= 20 architecture acceptance criteria, found {len(set(ac_ids))}")

    ac_set = set(ac_ids)
    for ar_id, row_body in ar_rows:
        ac_refs = re.findall(r"\b(AC-\d{3})\b", row_body)
        if not ac_refs:
            errors.append(f"{ar_id}: missing acceptance criteria coverage")
        for r in ac_refs:
            full_ac = f"SPEC-002-{r}"
            if full_ac not in ac_set:
                errors.append(f"{ar_id}: references unknown {full_ac}")

    # 4. Individual 122-FR & 16-NFR traceability
    fr_ind_path = spec2 / "traceability/fr-individual-traceability.md"
    fr_ind_txt = fr_ind_path.read_text(encoding="utf-8") if fr_ind_path.is_file() else ""
    mapped_frs = re.findall(r"^\|\s*`(SPEC-001-FR-\d{3})`", fr_ind_txt, re.M)
    expected_frs = {f"SPEC-001-FR-{i:03d}" for i in range(1, 123)}
    if set(mapped_frs) - expected_frs:
        errors.append(f"Unknown SPEC-001-FR IDs in fr-individual-traceability.md: {sorted(set(mapped_frs) - expected_frs)}")
    if expected_frs - set(mapped_frs):
        errors.append(f"Missing SPEC-001-FR mappings: {sorted(expected_frs - set(mapped_frs))[:5]} (total {len(expected_frs - set(mapped_frs))})")

    req_mat_path = spec2 / "traceability/requirement-architecture-matrix.md"
    req_mat = req_mat_path.read_text(encoding="utf-8") if req_mat_path.is_file() else ""
    for i in range(1, 17):
        nfr = f"NFR-{i:03d}"
        if nfr not in req_mat:
            errors.append(f"requirement-architecture-matrix.md missing SPEC-001-{nfr}")

    # 5. 35-module uniqueness & completeness
    mod_mat_path = spec2 / "traceability/module-architecture-matrix.md"
    mod_mat = mod_mat_path.read_text(encoding="utf-8") if mod_mat_path.is_file() else ""
    mod_list = re.findall(r"^\|\s*`(MOD-\d{2})`", mod_mat, re.M)
    if len(mod_list) != len(set(mod_list)):
        errors.append("Duplicate module mapping in module-architecture-matrix.md")
    expected_mods = {f"MOD-{i:02d}" for i in range(1, 36)}
    if set(mod_list) != expected_mods:
        errors.append(f"Missing modules in module-architecture-matrix.md: {sorted(expected_mods - set(mod_list))}")

    # 6. Downstream SPEC-003..069 coverage, register match, and version match
    reg_text = (root / "docs/releases/SPECIFICATION_REGISTER.md").read_text(encoding="utf-8")
    reg_rows = re.findall(
        r"^\|\s*`(SPEC-\d{3})`\s*\|\s*([^|]+)\|\s*[^|]+\|\s*[^|]+\|\s*`([^`]+)`\s*\|\s*`([^`]+)`",
        reg_text,
        re.M,
    )
    reg_map = {sid: (title.strip(), ver.strip(), br.strip()) for sid, title, ver, br in reg_rows}
    ds_path = spec2 / "traceability/downstream-specification-matrix.md"
    ds_text = ds_path.read_text(encoding="utf-8") if ds_path.is_file() else ""
    ds_specs: set[str] = set()
    for line in ds_text.splitlines():
        m_col1 = re.match(r"^\|\s*([^|]+)\|", line)
        if m_col1 and "SPEC-" in m_col1.group(1):
            ds_specs.update(_expand_spec_range(m_col1.group(1)))
    expected_ds = {f"SPEC-{i:03d}" for i in range(3, 70)}
    if expected_ds - ds_specs:
        errors.append(f"Downstream specs missing in downstream-specification-matrix.md: {sorted(expected_ds - ds_specs)}")
    if ds_specs - set(reg_map) or (set(_expand_spec_range(ds_text)) - set(reg_map)):
        unknown_all = sorted((ds_specs | set(_expand_spec_range(ds_text))) - set(reg_map))
        errors.append(f"Unknown specs in downstream-specification-matrix.md: {unknown_all}")
    for line in ds_text.splitlines():
        m = re.match(r"^\|\s*`?(SPEC-\d{3})`?\s*\|\s*`([^`]+)`\s*\|", line)
        if m and m.group(1) in reg_map:
            sid, ver = m.group(1), m.group(2)
            if reg_map[sid][1] != ver:
                errors.append(f"{sid}: version mismatch {ver} vs register {reg_map[sid][1]}")

    # 6b. Semantic ownership sanity checks (canonical register responsibilities)
    canonical_ds_keywords = {
        "SPEC-007": ("tenant_<id>", "Tenant isolation"),
        "SPEC-010": ("ObjectStorage", "Object storage"),
        "SPEC-015": ("Celery", "Worker foundation"),
        "SPEC-020": ("ai_gateway", "AI Gateway"),
        "SPEC-056": ("Billing", "Billing"),
        "SPEC-065": ("Backup/DR", "Backup and recovery"),
    }
    for sid, (kw, label) in canonical_ds_keywords.items():
        owner_rows = [
            ln for ln in ds_text.splitlines()
            if ln.startswith("|") and sid in _expand_spec_range(ln.split("|")[1])
        ]
        if not any(kw.lower() in r.lower() for r in owner_rows):
            errors.append(f"{sid}: missing canonical {label} ownership ({kw})")

    canonical_mod_specs = {
        "MOD-26": ("SPEC-020", "AI Gateway"),
        "MOD-33": ("SPEC-056", "Billing"),
    }
    for mod_id, (req_spec, label) in canonical_mod_specs.items():
        mod_rows = [ln for ln in mod_mat.splitlines() if ln.startswith(f"| `{mod_id}`")]
        if mod_rows and req_spec not in mod_rows[0]:
            errors.append(f"{mod_id}: must map to canonical {req_spec} ({label})")

    # 7. Valid ADR references, Phase D ratified statuses & approval evidence
    expected_adr_statuses = {
        "ADR-001": "Accepted (Conditional)",
        "ADR-002": "Accepted (Conditional)",
        "ADR-003": "Accepted",
        "ADR-004": "Accepted",
        "ADR-005": "Accepted (Conditional — Production Provider Deferred)",
    }
    adr_files = sorted((root / "docs/adr").glob("ADR-*.md"))
    valid_adrs = set(expected_adr_statuses)
    for adr in adr_files:
        adr_id = adr.name[:7]
        adr_txt = adr.read_text(encoding="utf-8")
        exp_status = expected_adr_statuses.get(adr_id)
        if exp_status:
            m_st = re.search(r"^\-\s*\*\*Status:\*\*\s*([^\n]+)", adr_txt, re.M)
            actual_st = m_st.group(1).strip() if m_st else ""
            if not actual_st.startswith(exp_status):
                errors.append(f"{adr.name}: expected Phase D status '{exp_status}', found {actual_st!r}")
            if "Product Owner Authorization" not in adr_txt:
                errors.append(f"{adr.name}: missing Product Owner Authorization evidence")
    for p in md_files:
        for ref in re.findall(r"\bADR-\d{3}\b", p.read_text(encoding="utf-8")):
            if ref not in valid_adrs:
                errors.append(f"{p.relative_to(root)}: invalid ADR reference {ref}")

    # 7b. Approval record & deferred/conditional preservation + no false runtime verification
    dec_txt = (spec2 / "decisions.md").read_text(encoding="utf-8")
    if "Product Owner" not in dec_txt or "2026-12-09" not in dec_txt:
        errors.append("decisions.md: missing Phase D Product Owner approval record")
    docket_path = spec2 / "audit/phase-d-decision-docket.md"
    if docket_path.is_file():
        docket_txt = docket_path.read_text(encoding="utf-8")
        if "`DEC-05` — `Deferred`" not in docket_txt or "`DEC-02` — `Accepted (Conditional)`" not in docket_txt:
            errors.append("phase-d-decision-docket.md: must preserve conditional and deferred decision statuses")
    for ac_id_rt in ("SPEC-002-AC-003", "SPEC-002-AC-006", "SPEC-002-AC-007", "SPEC-002-AC-009", "SPEC-002-AC-010", "SPEC-002-AC-011", "SPEC-002-AC-012", "SPEC-002-AC-015"):
        rt_rows = [ln for ln in ac_text.splitlines() if ln.startswith(f"| `{ac_id_rt}`")]
        if rt_rows and "Deferred" not in rt_rows[0]:
            errors.append(f"{ac_id_rt}: runtime-dependent AC must remain Deferred (not falsely completed)")

    # 8. Risk & open-question references
    risk_path = spec2 / "research/architecture-risk-register.md"
    risk_txt = risk_path.read_text(encoding="utf-8") if risk_path.is_file() else ""
    valid_risks = set(re.findall(r"`(ARCH-RISK-\d{3})`", risk_txt))
    if len(valid_risks) < 7:
        errors.append(f"Expected >= 7 ARCH-RISK entries, found {len(valid_risks)}")
    for p in md_files:
        for rref in re.findall(r"\bARCH-RISK-\d{3}\b", p.read_text(encoding="utf-8")):
            if rref not in valid_risks:
                errors.append(f"{p.relative_to(root)}: invalid risk reference {rref}")

    oq_path = spec2 / "research/open-questions.md"
    if not oq_path.is_file() or not re.findall(r"^\d+\.\s+\*\*", oq_path.read_text(encoding="utf-8"), re.M):
        errors.append("Missing or empty research/open-questions.md")

    counts = {
        "md_files": len(md_files),
        "ar_count": len(set(ar_ids)),
        "ac_count": len(set(ac_ids)),
        "frs_traced": len(set(mapped_frs) & expected_frs),
        "modules": len(set(mod_list)),
        "downstream_specs": len(ds_specs & expected_ds),
        "mermaid_diagrams": mermaid_count,
        "risks": len(valid_risks),
    }
    return errors, counts


def main() -> int:
    errors, c = validate_spec_002(ROOT)
    print(f"SPEC-002 Markdown files: {c['md_files']}")
    print(f"Architecture requirements (SPEC-002-AR-XXX): {c['ar_count']}")
    print(f"Architecture acceptance criteria (SPEC-002-AC-XXX): {c['ac_count']}")
    print(f"SPEC-001 FRs individually traced: {c['frs_traced']}/122")
    print(f"Modules mapped in architecture matrix: {c['modules']}/35")
    print(f"Downstream specs mapped (SPEC-003..069): {c['downstream_specs']}/67")
    print(f"Mermaid diagrams: {c['mermaid_diagrams']}")
    print(f"Architecture risks (ARCH-RISK-XXX): {c['risks']}")
    for e in errors:
        print(f"ERROR: {e}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
