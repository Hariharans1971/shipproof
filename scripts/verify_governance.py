#!/usr/bin/env python3
"""Cross-platform Phase C governance verification script for ShipProof."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_FILES = [
    ".specify/memory/constitution.md",
    "AGENTS.md",
    "README.md",
    "PROJECT_STATUS.md",
    "CONTRIBUTING.md",
    "SECURITY.md",
    "CHANGELOG.md",
    ".editorconfig",
    ".gitattributes",
    ".gitignore",
    "kilo.jsonc",
    ".github/copilot-instructions.md",
    ".github/PULL_REQUEST_TEMPLATE.md",
    ".github/ISSUE_TEMPLATE/spec.yml",
    ".github/ISSUE_TEMPLATE/feature.yml",
    ".github/ISSUE_TEMPLATE/bug_report.yml",
    ".agents/rules/shipproof-core.md",
    ".kilo/rules/shipproof-core.md",
    "docs/research/SPEC_FRAMEWORK_COMPARISON.md",
    "docs/releases/SPECIFICATION_REGISTER.md",
    "docs/releases/VERSION_ROADMAP.md",
    "docs/releases/BRANCH_PLAN.md",
    "docs/product/FEATURE_CATALOG.md",
    "docs/product/PRODUCT_ROADMAP.md",
    *[
        f"specs/000-project-constitution/{name}"
        for name in (
            "spec.md",
            "research.md",
            "plan.md",
            "tasks.md",
            "decisions.md",
            "acceptance-criteria.md",
            "verification.md",
        )
    ],
    *[
        f"docs/governance/{name}"
        for name in (
            "SPECIFICATION_WORKFLOW.md",
            "GIT_WORKFLOW.md",
            "CODING_STANDARDS.md",
            "QUALITY_GATES.md",
            "AGENT_GOVERNANCE.md",
            "DEPENDENCY_POLICY.md",
            "DOCUMENTATION_POLICY.md",
            "CHANGE_MANAGEMENT.md",
            "REQUIREMENT_TRACEABILITY.md",
        )
    ],
]

SKILL_SECTIONS = [
    "Purpose",
    "Inputs",
    "Prerequisites",
    "Applicable Specifications",
    "Workflow",
    "Restrictions",
    "Expected Outputs",
    "Verification Requirements",
    "Failure Handling",
]

DELIVERABLES_16 = [
    "Public landing website",
    "Product and feature pages",
    "Pricing and documentation pages",
    "Signup and signin",
    "Account onboarding",
    "Design system",
    "Dashboard",
    "Project management",
    "Background worker foundation",
    "Provider adapter architecture",
    "Database migrations",
    "CI/CD",
    "Staging environments",
    "Production deployment",
    "Backup and recovery",
    "Production verification",
]


def check_required_files() -> list[str]:
    return [p for p in REQUIRED_FILES if not (ROOT / p).is_file()]


def check_spec_register() -> tuple[list[str], int]:
    errors: list[str] = []
    text = (ROOT / "docs/releases/SPECIFICATION_REGISTER.md").read_text(encoding="utf-8")
    row_re = re.compile(
        r"^\|\s*`(SPEC-\d{3})`\s*\|\s*([^|]+)\|\s*([^|]+)\|\s*[^|]+\|\s*([^|]+)\|\s*`([^`]+)`\s*\|\s*([^|]+)\|"
    )
    specs: dict[str, tuple[str, list[str]]] = {}
    branches: dict[str, str] = {}
    for line in text.splitlines():
        m = row_re.match(line)
        if not m:
            continue
        sid, _title, _mod, _ver, branch, deps_raw = m.groups()
        if sid in specs:
            errors.append(f"Duplicate spec ID: {sid}")
        if branch in branches:
            errors.append(f"Duplicate branch {branch} for {sid} and {branches[branch]}")
        branches[branch] = sid
        deps = re.findall(r"SPEC-\d{3}", deps_raw)
        specs[sid] = (branch, deps)

    expected = {f"SPEC-{i:03d}" for i in range(70)}
    missing = sorted(expected - set(specs))
    extra = sorted(set(specs) - expected)
    if missing:
        errors.append(f"Missing spec IDs: {missing}")
    if extra:
        errors.append(f"Unexpected spec IDs: {extra}")

    # Validate dependency existence & cycle detection (DFS)
    state: dict[str, int] = {}

    def dfs(node: str) -> None:
        state[node] = 1
        for dep in specs[node][1]:
            if dep not in specs:
                errors.append(f"{node} depends on unknown {dep}")
            elif state.get(dep, 0) == 1:
                errors.append(f"Circular dependency involving {node} -> {dep}")
            elif state.get(dep, 0) == 0:
                dfs(dep)
        state[node] = 2

    for sid in specs:
        if state.get(sid, 0) == 0:
            dfs(sid)

    for item in DELIVERABLES_16:
        if item.lower() not in text.lower():
            errors.append(f"Missing engineering deliverable in register: {item}")

    return errors, len(specs)


def check_skills() -> tuple[list[str], int, int]:
    errors: list[str] = []
    skills = sorted((ROOT / ".agents/skills").glob("*/SKILL.md"))
    custom_count = 0
    speckit_count = 0
    for skill_path in skills:
        name = skill_path.parent.name
        content = skill_path.read_text(encoding="utf-8")
        if name.startswith("speckit-"):
            speckit_count += 1
            if not content.startswith("---"):
                errors.append(f"{name}: missing YAML frontmatter")
            continue
        custom_count += 1
        for sec in SKILL_SECTIONS:
            if not re.search(rf"^##\s+\d+\.\s+{re.escape(sec)}\b", content, re.M):
                errors.append(f"{name}: missing section '{sec}'")
    if custom_count != 20:
        errors.append(f"Expected 20 custom ShipProof skills, found {custom_count}")
    if speckit_count < 8:
        errors.append(f"Expected >= 8 official Spec Kit skills, found {speckit_count}")
    return errors, custom_count, speckit_count


def check_integration() -> list[str]:
    import json

    integ_path = ROOT / ".specify/integration.json"
    if not integ_path.is_file():
        return ["Missing .specify/integration.json"]
    data = json.loads(integ_path.read_text(encoding="utf-8"))
    errors: list[str] = []
    if data.get("integration") != "agy":
        errors.append(f"Expected Spec Kit integration 'agy', found {data.get('integration')!r}")
    if data.get("installed_integrations") != ["agy"]:
        errors.append(f"Expected installed_integrations ['agy'], found {data.get('installed_integrations')!r}")
    return errors


def check_markdown_files() -> tuple[list[str], list[str], list[str], int]:
    broken_links: list[str] = []
    oversized: list[str] = []
    secret_hits: list[str] = []
    secret_re = re.compile(
        r"(sk_live_|pk_live_|AKIA[0-9A-Z]{16}|BEGIN (RSA|OPENSSH|EC) PRIVATE KEY)"
    )
    link_re = re.compile(r"\[[^\]]+\]\((\.\.?/[^)#\s]+)(?:#[^)\s]+)?\)")

    excluded_dirs = {".git", ".specify", "node_modules", ".venv", ".next", ".turbo", "dist", "build", "coverage"}
    md_files = [
        p
        for p in ROOT.rglob("*.md")
        if not excluded_dirs.intersection(p.parts)
    ]
    for p in md_files:
        text = p.read_text(encoding="utf-8")
        lines = text.splitlines()
        if len(lines) >= 1000:
            oversized.append(f"{p.relative_to(ROOT)} ({len(lines)} lines)")
        for m in link_re.finditer(text):
            target = (p.parent / m.group(1)).resolve()
            if not target.exists():
                broken_links.append(f"{p.relative_to(ROOT)} -> {m.group(1)}")
        if secret_re.search(text):
            secret_hits.append(str(p.relative_to(ROOT)))

    return broken_links, oversized, secret_hits, len(md_files)


def main() -> int:
    missing_files = check_required_files()
    reg_errors, spec_count = check_spec_register()
    skill_errors, custom_skills, speckit_skills = check_skills()
    integ_errors = check_integration()
    broken_links, oversized, secret_hits, md_count = check_markdown_files()

    fc_text = (ROOT / "docs/product/FEATURE_CATALOG.md").read_text(encoding="utf-8")
    module_rows = re.findall(r"^\|\s*\d+\s*\|\s*\*\*[^|]+\*\*", fc_text, re.M)

    print(f"Missing required files: {len(missing_files)}")
    print(f"Specification register entries: {spec_count} (errors: {len(reg_errors)})")
    print(f"Product modules in FEATURE_CATALOG.md: {len(module_rows)}")
    print(f"Custom ShipProof skills verified: {custom_skills}")
    print(f"Official Spec Kit (agy) skills verified: {speckit_skills}")
    print(f"Skill/integration errors: {len(skill_errors) + len(integ_errors)}")
    print(f"Markdown files checked: {md_count}")
    print(f"Broken internal links: {len(broken_links)}")
    print(f"Files >= 1000 lines: {len(oversized)}")
    print(f"Secret pattern hits: {len(secret_hits)}")

    all_errors = (
        missing_files
        + reg_errors
        + skill_errors
        + integ_errors
        + broken_links
        + oversized
        + secret_hits
    )
    if len(module_rows) != 35:
        all_errors.append(f"Expected 35 product modules, found {len(module_rows)}")
    for err in all_errors:
        print(f"ERROR: {err}")
    return 1 if all_errors else 0


if __name__ == "__main__":
    sys.exit(main())
