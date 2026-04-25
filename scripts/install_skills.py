#!/usr/bin/env python3
"""Install repository skills into local client skill directories."""

from __future__ import annotations

import argparse
import os
import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"


def codex_home() -> Path:
    return Path(os.environ.get("CODEX_HOME", Path.home() / ".codex"))


def claude_home() -> Path:
    return Path(os.environ.get("CLAUDE_HOME", Path.home() / ".claude"))


TARGETS = {
    "codex": lambda: codex_home() / "skills",
    "claude": lambda: claude_home() / "skills",
}


def ignored_names(_: str, names: list[str]) -> set[str]:
    ignored = {".DS_Store", "__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache"}
    return {name for name in names if name in ignored or name.endswith(".pyc")}


def available_skills() -> list[Path]:
    if not SKILLS_DIR.exists():
        return []
    return sorted(path for path in SKILLS_DIR.iterdir() if path.is_dir() and path.name != "__pycache__")


def selected_skills(names: list[str]) -> list[Path]:
    skills = available_skills()
    if not names:
        return skills

    by_name = {path.name: path for path in skills}
    missing = sorted(set(names) - set(by_name))
    if missing:
        raise SystemExit(f"Unknown skill(s): {', '.join(missing)}")
    return [by_name[name] for name in names]


def install_skill(source: Path, destination_root: Path, dry_run: bool) -> None:
    destination = destination_root / source.name
    print(f"{source.relative_to(ROOT)} -> {destination}")
    if dry_run:
        return

    destination_root.mkdir(parents=True, exist_ok=True)
    if destination.exists():
        shutil.rmtree(destination)
    shutil.copytree(source, destination, ignore=ignored_names)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--target",
        choices=["all", *TARGETS],
        default="all",
        help="skill client to install into",
    )
    parser.add_argument(
        "--skill",
        action="append",
        default=[],
        help="skill name to install; may be passed multiple times",
    )
    parser.add_argument("--dry-run", action="store_true", help="print actions without copying files")
    args = parser.parse_args()

    skills = selected_skills(args.skill)
    if not skills:
        print("No skills found. Add skills under skills/<skill-name>/ first.")
        return 0

    targets = list(TARGETS) if args.target == "all" else [args.target]
    for target in targets:
        destination_root = TARGETS[target]()
        print(f"\n[{target}] {destination_root}")
        for skill in skills:
            install_skill(skill, destination_root, args.dry_run)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
