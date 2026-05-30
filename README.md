# Agent Skills

This repository stores reusable Agent Skills.

The canonical skill format is the portable Agent Skills layout: each skill is a directory with a required `SKILL.md` file. Keep skill packages client-neutral unless a specific client requires an adapter at install time.

## Repository Layout

```text
skills/
  <skill-name>/
    SKILL.md
    scripts/
    references/
    assets/
templates/
  skill/
scripts/
  install_skills.py
  validate_skills.py
```

## Skill Layout

Every skill must have a `SKILL.md` file with YAML frontmatter:

```markdown
---
name: example-skill
description: Use when an agent needs to ...
---

# Example Skill

Concise instructions for the agent.
```

Recommended optional files:

- `scripts/`: deterministic helpers the agent can run.
- `references/`: detailed context the agent should load only when needed.
- `assets/`: templates, images, or other files used as output resources.
- `agents/openai.yaml`: Codex-specific metadata (e.g. `policy.allow_implicit_invocation: false` to require explicit invocation).

Optional frontmatter keys (`license`, `argument-hint`, `disable-model-invocation`, and others) are documented in [AGENTS.md](AGENTS.md#optional-frontmatter-fields). The validator warns on unrecognized keys to catch typos.

Do not add README or changelog files inside individual skill directories. Put repository-level documentation here instead.

Skills imported from other repositories must keep their `license:` frontmatter and be recorded in [ATTRIBUTIONS.md](ATTRIBUTIONS.md).

## Copy Targets

- Codex: install skills to `$CODEX_HOME/skills`, or `~/.codex/skills` when `CODEX_HOME` is not set. Codex also discovers `~/.agents/skills/` and repo-local `.agents/skills/`; the `$CODEX_HOME/skills` location is currently the deprecated-but-supported backcompat path.
- Claude Code: install skills to `$CLAUDE_HOME/skills`, or `~/.claude/skills` when `CLAUDE_HOME` is not set.
- Claude project skills: copy a skill under a project's `.claude/skills/<skill-name>/`.

## Add a Skill

```sh
cp -R templates/skill skills/my-skill
```

Then edit `skills/my-skill/SKILL.md`:

- Replace `name: skill-name` with `name: my-skill`.
- Replace the description with concrete trigger language: what the skill helps with, when to use it, and important user terms or file types.
- Replace `# Skill Name` with the human-readable skill title.
- Keep the main instructions concise and move detailed context to `references/`.
- Delete unused `.gitkeep` files only after adding real files to those directories.

```sh
python3 scripts/validate_skills.py
```

## Install Locally

This section is intentionally client-specific. Skill packages under `skills/` should stay portable; only copying/installing needs client names.

Install all repository skills into both Codex and Claude personal skill directories:

```sh
python3 scripts/install_skills.py --target all
```

Install one skill:

```sh
python3 scripts/install_skills.py --target claude --skill my-skill
python3 scripts/install_skills.py --target codex --skill my-skill
```

Preview without copying:

```sh
python3 scripts/install_skills.py --target all --dry-run
```

## Validate

```sh
python3 scripts/validate_skills.py
```

The validator checks that each skill has:

- `SKILL.md`
- required `name` and `description` frontmatter
- a folder name matching the skill name
- Agent Skills naming and description length constraints
- no extra documentation files inside the skill folder

It also emits non-failing warnings for unrecognized frontmatter keys and
unrecognized `agents/openai.yaml` policy keys, so typos surface in CI without
blocking the build. CI runs the validator and an install dry-run on every push
and pull request (see [.github/workflows/validate.yml](.github/workflows/validate.yml)).
