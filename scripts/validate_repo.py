#!/usr/bin/env python3
"""Repository validator for NULLBIAS.

Checks required files, SKILL.md frontmatter and length rules, internal markdown
references, slash-command registration, and JSON schema syntax.
"""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

REQUIRED_FILES = [
    "SKILL.md",
    "AGENTS.md",
    "README.md",
    "LICENSE",
    "CHANGELOG.md",
    "CONTRIBUTING.md",
    "SECURITY.md",
    "CODE_OF_CONDUCT.md",
    ".gitignore",
    ".github/workflows/ci.yml",
    ".github/PULL_REQUEST_TEMPLATE.md",
    ".github/ISSUE_TEMPLATE/contradiction_report.md",
    ".github/ISSUE_TEMPLATE/test_case_proposal.md",
    "agents/truthcore.md",
    "agents/realitycheck.md",
    "agents/researchx.md",
    "agents/failurepredictor.md",
    "agents/futurecast.md",
    "agents/devils-advocate.md",
    "agents/optimizer.md",
    "agents/finaljudge.md",
    "workflows/deep-analysis.md",
    "workflows/feasibility-audit.md",
    "workflows/research-verification.md",
    "workflows/failure-analysis.md",
    "workflows/future-prediction.md",
    "frameworks/truth-scoring.md",
    "frameworks/evidence-grading.md",
    "frameworks/risk-assessment.md",
    "frameworks/confidence-calibration.md",
    "templates/project-audit.md",
    "templates/research-report.md",
    "templates/final-verdict.md",
    "tests/anti-sycophancy-tests.md",
    "tests/hallucination-tests.md",
    "tests/contradiction-tests.md",
    "tests/feasibility-tests.md",
    "schemas/agent-brief.schema.json",
    "schemas/final-verdict.schema.json",
    "scripts/validate_repo.py",
    "scripts/run_evals.py",
    "examples/01-not-feasible-json-db.md",
    "examples/02-feasible-internal-automation.md",
    "examples/03-uncertain-revenue-forecast.md",
    "domains/software-architecture.md",
    "domains/financial-and-cost.md",
    "domains/high-stakes-medical-legal.md",
    "docs/platform-adapters.md",
    "docs/runtime-budgets.md",
    "docs/calibration-log.md",
]

REQUIRED_COMMANDS = [
    "/overmind",
    "/truth",
    "/reality-check",
    "/deep-research",
    "/failure-test",
    "/futurecast",
    "/optimize",
    "/cost-audit",
    "/optimize",
    "/cost-audit",
    "/verdict",
    "/fact-check",
]

INTERNAL_REF_RE = re.compile(
    r"\b((?:agents|workflows|frameworks|templates|tests|schemas|scripts|examples|domains|docs)/[A-Za-z0-9_.\-]+\.(?:md|json|py))\b"
)


def validate(root: Path) -> tuple[list[str], dict[str, int]]:
    errors: list[str] = []
    stats = {
        "files_checked": 0,
        "refs_checked": 0,
        "schemas_checked": 0,
        "skill_lines": 0,
    }

    for rel in REQUIRED_FILES:
        path = root / rel
        if not path.is_file():
            errors.append(f"Missing required file: {rel}")
            continue
        size = path.stat().st_size
        if size < 50:
            errors.append(f"File appears empty/stab ({size} bytes): {rel}")
        stats["files_checked"] += 1

    # Validate SKILL.md
    skill_path = root / "SKILL.md"
    if skill_path.is_file():
        skill_text = skill_path.read_text(encoding="utf-8")
        lines = skill_text.splitlines()
        stats["skill_lines"] = len(lines)
        if len(lines) >= 500:
            errors.append(f"SKILL.md has {len(lines)} lines (must be < 500).")
        if "\u2014" in skill_text or "\u2013" in skill_text:
            errors.append("SKILL.md contains em-dash or en-dash characters.")

        fm_match = re.match(r"^---\n(.*?)\n---\n", skill_text, re.S)
        if not fm_match:
            errors.append("SKILL.md is missing valid YAML frontmatter.")
        else:
            fm = fm_match.group(1)
            name_m = re.search(r"^name:\s*(.+)$", fm, re.M)
            desc_m = re.search(r"^description:\s*(.+)$", fm, re.M)
            if not name_m or not re.match(r"^[a-z0-9]+(-[a-z0-9]+)*$", name_m.group(1).strip()):
                errors.append("SKILL.md frontmatter 'name' must be lowercase kebab-case.")
            if not desc_m or len(desc_m.group(1).strip()) > 1024:
                errors.append("SKILL.md frontmatter 'description' missing or > 1024 chars.")

        for cmd in REQUIRED_COMMANDS:
            if cmd not in skill_text:
                errors.append(f"Command missing from SKILL.md: {cmd}")

    # Validate JSON schemas
    for rel in REQUIRED_FILES:
        if rel.endswith(".json"):
            p = root / rel
            if p.is_file():
                try:
                    data = json.loads(p.read_text(encoding="utf-8"))
                    if "$schema" not in data or "required" not in data:
                        errors.append(f"JSON schema missing $schema or required: {rel}")
                    stats["schemas_checked"] += 1
                except json.JSONDecodeError as exc:
                    errors.append(f"Invalid JSON in {rel}: {exc}")

    # Validate internal references across markdown files
    for rel in REQUIRED_FILES:
        if not rel.endswith(".md"):
            continue
        p = root / rel
        if not p.is_file():
            continue
        content = p.read_text(encoding="utf-8")
        for ref in INTERNAL_REF_RE.findall(content):
            stats["refs_checked"] += 1
            if not (root / ref).is_file():
                errors.append(f"Broken reference in {rel} -> {ref}")

    return errors, stats


def main() -> int:
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    errors, stats = validate(root)
    print(f"Repository: {root}")
    print(f"Files checked: {stats['files_checked']}/{len(REQUIRED_FILES)}")
    print(f"JSON schemas checked: {stats['schemas_checked']}")
    print(f"Internal references checked: {stats['refs_checked']}")
    print(f"SKILL.md line count: {stats['skill_lines']}")
    print(f"Errors: {len(errors)}")
    for err in errors:
        print(f"  [ERROR] {err}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
