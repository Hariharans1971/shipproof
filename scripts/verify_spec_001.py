#!/usr/bin/env python3
"""Verify SPEC-001 formal product specification completeness, uniqueness, and cross-references."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VALID_RELEASES = {f"v0.{i}.0" for i in range(1, 10)} | {"v1.0.0"}
FR_FILES = (
    "product/feature-requirements-core.md",
    "product/feature-requirements-assurance.md",
    "product/feature-requirements-delivery.md",
    "product/feature-requirements-governance.md",
)


def _expand_spec_refs(raw: str) -> list[str]:
    refs = re.findall(r"SPEC-\d{3}", raw)
    for rm in re.finditer(r"SPEC-(\d{3})[`\s]*[–-][`\s]*SPEC-(\d{3})", raw):
        for n in range(int(rm.group(1)), int(rm.group(2)) + 1):
            s = f"SPEC-{n:03d}"
            if s not in refs:
                refs.append(s)
    return refs


def validate_spec_001(root: Path = ROOT) -> tuple[list[str], dict[str, int]]:
    errors: list[str] = []
    spec_dir = root / "specs/001-product-specification"

    # 1. Load valid SPEC-XXX IDs from SPECIFICATION_REGISTER.md
    reg_path = root / "docs/releases/SPECIFICATION_REGISTER.md"
    reg_specs = set(re.findall(r"^\|\s*`(SPEC-\d{3})`", reg_path.read_text(encoding="utf-8"), re.M))

    # 2. Check all 35 modules (sections 1..30, line ceiling, features)
    modules = sorted((spec_dir / "modules").glob("MOD-*.md"))
    if len(modules) != 35:
        errors.append(f"Expected 35 module specs, found {len(modules)}")

    mod_features: dict[str, set[str]] = {}
    for m in modules:
        text = m.read_text(encoding="utf-8")
        if len(text.splitlines()) >= 1000:
            errors.append(f"Oversized module file: {m.name}")
        sec_nums = [int(x) for x in re.findall(r"^(\d+)\.\s+\*\*", text, re.M)]
        if sec_nums != list(range(1, 31)):
            errors.append(f"{m.name}: missing or unordered sections 1..30")
        mod_id = m.name[:6]
        feats = set(re.findall(r"MOD-\d{2}-FEAT-\d{3}", text))
        mod_features[mod_id] = feats
        for s in _expand_spec_refs(text):
            if s not in reg_specs:
                errors.append(f"{m.name}: unknown spec reference {s}")

    # 3. Check 122 feature-level FRs (uniqueness & completeness)
    fr_defs: dict[str, str] = {}
    fr_row_re = re.compile(
        r"^\|\s*`(SPEC-001-FR-\d{3})`\s*\|\s*`(MOD-\d{2}-FEAT-\d{3})`.*?`(SPEC-001-AC-MOD\d{2}-\d{2})`",
        re.M,
    )
    for rel_path in FR_FILES:
        fpath = spec_dir / rel_path
        if not fpath.is_file():
            errors.append(f"Missing FR file: {rel_path}")
            continue
        ftext = fpath.read_text(encoding="utf-8")
        if len(ftext.splitlines()) >= 1000:
            errors.append(f"Oversized FR file: {rel_path}")
        for m in fr_row_re.finditer(ftext):
            fr_id, feat_id, _ac_id = m.groups()
            if fr_id in fr_defs:
                errors.append(f"Duplicate FR definition: {fr_id}")
            fr_defs[fr_id] = feat_id

    # 4. Check feature-level ACs + core ACs
    fac_path = spec_dir / "product/feature-acceptance-criteria.md"
    fac_defs: dict[str, str] = {}
    if fac_path.is_file():
        for m in re.finditer(
            r"^\|\s*`(SPEC-001-AC-MOD\d{2}-\d{2})`\s*\|\s*`(MOD-\d{2}-FEAT-\d{3})`",
            fac_path.read_text(encoding="utf-8"),
            re.M,
        ):
            ac_id, feat_id = m.groups()
            if ac_id in fac_defs:
                errors.append(f"Duplicate feature AC definition: {ac_id}")
            fac_defs[ac_id] = feat_id
    else:
        errors.append("Missing product/feature-acceptance-criteria.md")

    ac_text = (spec_dir / "acceptance-criteria.md").read_text(encoding="utf-8")
    core_ac = re.findall(r"^-\s*`(SPEC-001-AC-\d{3})`", ac_text, re.M)
    if len(core_ac) != len(set(core_ac)):
        errors.append("Duplicate core AC IDs in acceptance-criteria.md")

    # 5. Cross-check feature-inventory.md (no orphan features, valid FR/AC/SPEC/Release)
    fi_text = (spec_dir / "product/feature-inventory.md").read_text(encoding="utf-8")
    fi_re = re.compile(
        r"^\|\s*`(MOD-\d{2}-FEAT-\d{3})`\s*\|\s*`(MOD-\d{2})`\s*\|\s*([^|]+)\|\s*`(SPEC-001-FR-\d{3})`\s*\|\s*`(SPEC-001-AC-MOD\d{2}-\d{2})`\s*\|\s*([^|]+)\|\s*`([^`]+)`\s*\|",
        re.M,
    )
    fi_feats: dict[str, str] = {}
    for m in fi_re.finditer(fi_text):
        fid, mod, _fname, fr_id, ac_id, specs_raw, rel = [x.strip() for x in m.groups()]
        if fid in fi_feats:
            errors.append(f"Duplicate feature in feature-inventory.md: {fid}")
        fi_feats[fid] = mod
        if fr_id not in fr_defs:
            errors.append(f"{fid}: references missing FR {fr_id}")
        elif fr_defs[fr_id] != fid:
            errors.append(f"{fid}: FR {fr_id} mapped to {fr_defs[fr_id]}")
        if ac_id not in fac_defs:
            errors.append(f"{fid}: references missing AC {ac_id}")
        elif fac_defs[ac_id] != fid:
            errors.append(f"{fid}: AC {ac_id} mapped to {fac_defs[ac_id]}")
        for s in _expand_spec_refs(specs_raw):
            if s not in reg_specs:
                errors.append(f"{fid}: references unknown spec {s}")
        rel_clean = rel.split(" ")[0]
        if rel_clean not in VALID_RELEASES:
            errors.append(f"{fid}: invalid release mapping {rel!r}")

    all_mod_feats = {f for fs in mod_features.values() for f in fs}
    if set(fi_feats) != all_mod_feats:
        missing_in_fi = sorted(all_mod_feats - set(fi_feats))
        extra_in_fi = sorted(set(fi_feats) - all_mod_feats)
        if missing_in_fi:
            errors.append(f"Features in modules missing from feature-inventory: {missing_in_fi}")
        if extra_in_fi:
            errors.append(f"Orphan features in feature-inventory not in modules: {extra_in_fi}")

    # 6. Check NFRs have verification methods
    nfr_text = (spec_dir / "product/product-success-metrics.md").read_text(encoding="utf-8")
    nfr_rows = re.findall(
        r"^\|\s*`(SPEC-001-NFR-\d{3})`\s*\|\s*([^|]+)\|\s*([^|]+)\|\s*([^|]+)\|\s*([^|]+)\|\s*([^|]+)\|",
        nfr_text,
        re.M,
    )
    for nid, _cat, cond, target, ver, _rel in nfr_rows:
        if not cond.strip() or not target.strip() or not ver.strip():
            errors.append(f"{nid}: missing conditions, target, or verification method")

    # 7. Business rules, personas, pages, roles
    br_text = (spec_dir / "product/business-rules.md").read_text(encoding="utf-8")
    br_list = re.findall(r"^\|\s*`(BR-\d{3})`", br_text, re.M)
    if len(br_list) != len(set(br_list)):
        errors.append("Duplicate BR-XXX IDs in business-rules.md")

    persona_text = (spec_dir / "product/user-roles-and-personas.md").read_text(encoding="utf-8")
    personas = set(re.findall(r"`(B2[BC]-\d{2})`", persona_text))

    pub_cats = re.findall(r"^\|\s*\d+\s*\|\s*\*\*[^|]+\*\*", (spec_dir / "product/public-page-inventory.md").read_text(encoding="utf-8"), re.M)
    app_cats = re.findall(r"^\|\s*\d+\s*\|\s*\*\*[^|]+\*\*", (spec_dir / "product/application-page-inventory.md").read_text(encoding="utf-8"), re.M)

    role_text = (spec_dir / "product/role-permission-matrix.md").read_text(encoding="utf-8")
    header_line = [ln for ln in role_text.splitlines() if ln.startswith("| Capability / Action")][0]
    role_cols = [c.strip() for c in header_line.split("|") if c.strip()][1:]

    if len(fr_defs) != 122:
        errors.append(f"Expected 122 feature-level FRs, found {len(fr_defs)}")
    if len(fac_defs) != 122:
        errors.append(f"Expected 122 feature-level ACs, found {len(fac_defs)}")
    if len(pub_cats) < 13:
        errors.append(f"Expected >= 13 public page categories, found {len(pub_cats)}")
    if len(app_cats) < 22:
        errors.append(f"Expected >= 22 app page categories, found {len(app_cats)}")
    if len(role_cols) != 11:
        errors.append(f"Expected 11 roles, found {len(role_cols)}")

    counts = {
        "modules": len(modules),
        "features": len(fi_feats),
        "frs": len(fr_defs),
        "nfrs": len(nfr_rows),
        "feature_acs": len(fac_defs),
        "core_acs": len(set(core_ac)),
        "total_acs": len(fac_defs) + len(set(core_ac)),
        "brs": len(set(br_list)),
        "personas": len(personas),
        "pub_cats": len(pub_cats),
        "app_cats": len(app_cats),
        "roles": len(role_cols),
    }
    return errors, counts


def main() -> int:
    errors, c = validate_spec_001(ROOT)
    print(f"Module specs: {c['modules']}")
    print(f"Unique features (MOD-XX-FEAT-XXX): {c['features']}")
    print(f"Functional requirements (SPEC-001-FR-XXX): {c['frs']}")
    print(f"Non-functional requirements (SPEC-001-NFR-XXX): {c['nfrs']}")
    print(f"Acceptance criteria (feature + core): {c['total_acs']} ({c['feature_acs']} feature + {c['core_acs']} core)")
    print(f"Business rules (BR-XXX): {c['brs']}")
    print(f"Personas (B2C + B2B): {c['personas']}")
    print(f"Public page categories: {c['pub_cats']}")
    print(f"Application page categories: {c['app_cats']}")
    print(f"Conceptual roles in matrix: {c['roles']}")
    for e in errors:
        print(f"ERROR: {e}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
