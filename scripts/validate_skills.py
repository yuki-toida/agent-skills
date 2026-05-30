#!/usr/bin/env python3
"""Validate the repository's agent skill layout."""

from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9](?:[a-z0-9-]*[a-z0-9])?$")
QUOTED_VALUE_RE = re.compile(r"""^(['"]).*\1$""")
DISALLOWED_DOCS = {
    "README.md",
    "INSTALLATION_GUIDE.md",
    "QUICK_REFERENCE.md",
    "CHANGELOG.md",
}

# Frontmatter keys this repository recognizes. Unknown keys are warned about
# (to catch typos), not rejected, because different clients accept different
# fields. See AGENTS.md "Optional Frontmatter Fields".
KNOWN_FRONTMATTER_KEYS = {
    "name",
    "description",
    "license",
    "compatibility",
    "argument-hint",
    "disable-model-invocation",
    "allowed-tools",
    "model",
}

# Recognized keys inside a skill's Codex sibling `agents/openai.yaml`.
KNOWN_OPENAI_POLICY_KEYS = {"allow_implicit_invocation", "products"}


def parse_frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        raise ValueError("missing YAML frontmatter")

    values: dict[str, str] = {}
    for index, line in enumerate(lines[1:], start=2):
        if line == "---":
            if index == 2:
                raise ValueError("empty YAML frontmatter")
            return values
        if ":" not in line:
            raise ValueError(f"invalid frontmatter line {index}: {line!r}")
        key, value = line.split(":", 1)
        value = value.strip()
        if value.startswith(("[", "{")) and not QUOTED_VALUE_RE.match(value):
            raise ValueError(
                f"invalid frontmatter line {index}: quote YAML collection-like scalar values"
            )
        values[key.strip()] = value.strip('"').strip("'")

    raise ValueError("unterminated YAML frontmatter")


def validate_openai_metadata(skill_dir: Path) -> tuple[list[str], list[str]]:
    """Lightly validate a Codex `agents/openai.yaml` sibling file when present.

    Catches policy-key typos that would silently disable invocation control.
    """
    errors: list[str] = []
    warnings: list[str] = []
    meta_file = skill_dir / "agents" / "openai.yaml"
    if not meta_file.exists():
        return errors, warnings

    rel = meta_file.relative_to(ROOT)
    text = meta_file.read_text(encoding="utf-8")
    in_policy = False
    for raw in text.splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        indent = len(raw) - len(raw.lstrip())
        if indent == 0:
            in_policy = raw.startswith("policy:")
            continue
        if in_policy and ":" in raw:
            key = raw.split(":", 1)[0].strip()
            if key and key not in KNOWN_OPENAI_POLICY_KEYS:
                warnings.append(f"{rel}: unknown policy key {key!r} (possible typo)")
    return errors, warnings


def validate_skill(skill_dir: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    skill_file = skill_dir / "SKILL.md"

    if not skill_file.exists():
        return [f"{skill_dir.relative_to(ROOT)}: missing SKILL.md"], warnings

    try:
        skill_text = skill_file.read_text(encoding="utf-8")
        frontmatter = parse_frontmatter(skill_file)
    except ValueError as exc:
        return [f"{skill_file.relative_to(ROOT)}: {exc}"], warnings

    name = frontmatter.get("name", "")
    description = frontmatter.get("description", "")
    compatibility = frontmatter.get("compatibility", "")

    if not name:
        errors.append(f"{skill_file.relative_to(ROOT)}: missing name")
    elif len(name) > 64:
        errors.append(f"{skill_file.relative_to(ROOT)}: name must be 64 characters or fewer")
    elif not NAME_RE.match(name):
        errors.append(f"{skill_file.relative_to(ROOT)}: name must be lowercase kebab-case")
    elif "--" in name:
        errors.append(f"{skill_file.relative_to(ROOT)}: name must not contain consecutive hyphens")
    elif name != skill_dir.name:
        errors.append(
            f"{skill_file.relative_to(ROOT)}: name {name!r} must match directory {skill_dir.name!r}"
        )

    if not description:
        errors.append(f"{skill_file.relative_to(ROOT)}: missing description")
    elif len(description) > 1024:
        errors.append(f"{skill_file.relative_to(ROOT)}: description must be 1024 characters or fewer")
    elif "<" in description or ">" in description:
        errors.append(f"{skill_file.relative_to(ROOT)}: description must not contain XML-like tags")

    if compatibility and len(compatibility) > 500:
        errors.append(f"{skill_file.relative_to(ROOT)}: compatibility must be 500 characters or fewer")

    placeholders = ["skill-name", "<specific outcome>", "<domain", "<important terms>", "<user intent>"]
    for placeholder in placeholders:
        if placeholder in skill_text:
            errors.append(f"{skill_file.relative_to(ROOT)}: replace template placeholder {placeholder!r}")

    for doc_name in DISALLOWED_DOCS:
        doc_path = skill_dir / doc_name
        if doc_path.exists():
            errors.append(f"{doc_path.relative_to(ROOT)}: move repository docs out of skill directories")

    for key in frontmatter:
        if key not in KNOWN_FRONTMATTER_KEYS:
            warnings.append(f"{skill_file.relative_to(ROOT)}: unknown frontmatter key {key!r} (possible typo)")

    meta_errors, meta_warnings = validate_openai_metadata(skill_dir)
    errors.extend(meta_errors)
    warnings.extend(meta_warnings)

    return errors, warnings


def main() -> int:
    if not SKILLS_DIR.exists():
        print("No skills/ directory yet. Create skills/<skill-name>/SKILL.md to add one.")
        return 0

    skill_dirs = sorted(path for path in SKILLS_DIR.iterdir() if path.is_dir())
    if not skill_dirs:
        print("No skills found.")
        return 0

    errors: list[str] = []
    warnings: list[str] = []
    for skill_dir in skill_dirs:
        skill_errors, skill_warnings = validate_skill(skill_dir)
        errors.extend(skill_errors)
        warnings.extend(skill_warnings)

    for warning in warnings:
        print(f"WARNING: {warning}", file=sys.stderr)

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    print(f"Validated {len(skill_dirs)} skill(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
