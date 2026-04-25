# Agent Instructions

This repository is a collection of portable Agent Skills.

## Rules

- Put installable skills under `skills/<skill-name>/`.
- Treat `skills/<skill-name>/` as the canonical portable skill package.
- Keep each skill self-contained.
- Keep `SKILL.md` concise; move long domain details to `references/`.
- Keep skill content client-neutral unless a specific install/copy adapter requires otherwise.
- Use standard `SKILL.md` frontmatter and relative file references.
- Use `scripts/` for deterministic helpers and repeatable transformations.
- Use `assets/` for files the skill copies or modifies as task artifacts.
- Do not add `README.md`, `CHANGELOG.md`, or installation guides inside a skill directory.
- When adding a skill, follow the `README.md` Add a Skill checklist and replace every template placeholder.
- Run `python3 scripts/validate_skills.py` before finishing changes.
- Use `python3 scripts/install_skills.py --target all --dry-run` to check install destinations when changing packaging behavior.

## Naming

Skill directory names and `name:` values must match, use lowercase kebab-case, and stay within 64 characters.

## Description Quality

Write `description:` as activation guidance for agents. It should state when to use the skill, what user intent it covers, and any important domain terms, tools, or file types. Avoid generic descriptions that could apply to many skills.
