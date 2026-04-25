# Harness Engineering Rubric

Use this reference when evaluating or improving an agent harness.

Use the full rubric only for broad assessments. For ordinary requests, prefer a short no-change triage unless the user asks for `fix`, `prune`, scoring, or a comprehensive review.

## Primary Sources

- [OpenAI, "Harness engineering: leveraging Codex in an agent-first world"](https://openai.com/index/harness-engineering/): engineering shifts from writing code to designing environments, specifying intent, and building feedback loops; agents need repository legibility, local validation, observability, and concise maps instead of giant instruction manuals.
- [OpenAI Codex AGENTS.md guide](https://developers.openai.com/codex/guides/agents-md): Codex builds an instruction chain from global and project `AGENTS.md` / `AGENTS.override.md` files; closer files override earlier guidance; large combined guidance can hit size limits.
- [OpenAI, "Unrolling the Codex agent loop"](https://openai.com/index/unrolling-the-codex-agent-loop/): the harness assembles instructions, tools, user input, environment context, skills metadata, sandbox details, and observations into the agent loop.
- [Anthropic Claude Code memory docs](https://code.claude.com/docs/en/memory): `CLAUDE.md` is persistent context; use it for facts and rules that apply every session; move multi-step procedures or narrow-scope guidance to skills or scoped rules.
- [Anthropic Claude Code skills docs](https://code.claude.com/docs/en/skills): skills are `SKILL.md` packages loaded when relevant; `description` controls activation; supporting files keep large details out of always-loaded context.
- [Agent Skills specification](https://agentskills.io/specification): a portable skill is a directory with `SKILL.md`; `name` and `description` are required; `scripts/`, `references/`, and `assets/` support progressive disclosure.

## Evaluation Questions

## Evidence Levels

- A: executed commands, test results, CI results, reproduced logs, observed product behavior.
- B: configuration files, code, schemas, workflow files, mechanical constraints.
- C: documentation, specs, plans, review notes.
- D: model inference only.

Do not treat D-only findings as high confidence. Use `unknown` rather than filling gaps with speculation.

### 1. Always-Loaded Context

- Is there a clear root instruction file for coding agents?
- Is the file short enough to be read and obeyed consistently?
- Does it contain only stable, broadly applicable rules?
- Are commands specific enough to run, such as `npm test`, `make lint`, or `python3 scripts/validate.py`?
- Are broad preferences separated from task-specific procedures?

Red flags:

- A long instruction file that duplicates README, architecture docs, and playbooks.
- Vague rules such as "write good tests" without naming the expected checks.
- Conflicting instructions between `AGENTS.md`, `CLAUDE.md`, nested rules, and README files.
- Entrypoints reference nonexistent paths, commands, packages, or workflows.

### 2. Progressive Disclosure

- Are narrow workflows represented as skills, scoped rules, scripts, or references?
- Does each skill have a concrete `description` that says when to use it?
- Are large examples, API references, and domain docs outside the main instruction file?
- Are file references relative and easy for agents to load?

Red flags:

- Multi-step procedures embedded in always-loaded files.
- Skills with generic descriptions that could trigger for anything.
- Reference files that are never mentioned from the entrypoint.
- Stale workaround notes remain after the original tool or model limitation no longer applies.

### 3. Environment and Setup

- Can a fresh agent discover how to install dependencies, start services, and run checks?
- Are setup commands safe and idempotent?
- Are required environment variables documented without exposing secrets?
- Are generated files, caches, and local-only settings ignored by git?
- Are client-specific install paths documented as adapters rather than baked into portable skill content?

Red flags:

- "Ask someone for setup" instructions.
- Hidden local dependencies that only exist on one developer machine.
- Secrets or tokens in committed examples.
- Client-specific setup duplicated across multiple files with no canonical source.

### 4. Feedback Loops

- Can agents validate their own changes locally?
- Are lint, unit, integration, UI, and smoke checks documented with expected cost or scope?
- Does CI mirror the local checks closely enough to prevent surprise failures?
- For UI or service work, can agents inspect screenshots, DOM state, logs, metrics, traces, or test artifacts?
- Are there changed-file or targeted validation lanes for routine work, plus a full gate for release or landing work?
- Is there a post-install or smoke check for skill repositories?

Red flags:

- No runnable validation path.
- CI-only checks with no local equivalent.
- UI behavior that requires human screenshots or manual copy/paste to inspect.
- Only a full expensive test suite is documented, causing agents to skip validation for small changes.
- Test commands exist in docs but fail immediately because dependencies, fixtures, seeds, or services are undocumented.

### 5. Tooling and Legibility

- Are MCP servers, CLI tools, browser tools, or local scripts documented where agents can find them?
- Is repository state observable through commands rather than tribal knowledge?
- Are common investigation tasks packaged as scripts or skills?
- Are client integrations represented through a small adapter layer with stable keys, install paths, and output locations?

Red flags:

- Agents need humans to paste logs, screenshots, or deployment status.
- Tool setup exists but no instructions explain when to use each tool.
- Client-specific paths and command formats are scattered through shared docs.

### 6. Safety and Boundaries

- Are destructive operations explicitly gated?
- Are deploys, external writes, production data access, and credential changes separated from routine edit workflows?
- Are dependency additions and migrations governed by clear review rules?
- Are client-specific behaviors isolated when the repo aims to be portable?
- Are release, publish, advisory, or credential workflows routed through explicit skills or scripts that require user approval?

Red flags:

- Automatic deploy or destructive cleanup instructions in a broadly triggered skill.
- Skills that pre-approve broad shell commands without a narrow purpose.
- Vendor-specific instruction files that duplicate the portable source of truth.
- Release or publish commands appear in generic always-loaded instructions without approval language.

### 7. Harness Garbage Collection

- Are old docs, paths, commands, hooks, rules, skills, and workaround notes still true?
- Are duplicated rules consolidated into one source of truth?
- Are advisory rules that still matter promoted to mechanical checks?
- Are advisory rules that no longer matter removed?
- Would deleting or shortening a harness artifact make the agent path clearer without losing a real constraint?

Red flags:

- Instructions have accumulated but no longer match the repository.
- Multiple files repeat the same rule with slightly different wording.
- A workaround is optimized for an old model, tool limitation, or one-off failure.
- A rule exists only because of a past failure but no longer has evidence or enforcement.

### 8. Advanced Distribution and Sync

Use this section only for skill catalogs, generated skills, vendored skills, or multi-client distribution.

- Is the canonical location for portable skills clear?
- Are client-native locations produced by copy, symlink, installer, or adapter rather than manual duplication?
- Can an agent verify that installed skills match the repository source?
- For generated or third-party skills, is the source repository, version, commit, or sync policy recorded?

Red flags:

- Two copies of the same skill can drift with no sync command.
- Client-specific generated output is edited directly.
- No install verification or troubleshooting path exists.
- Synced third-party skills are edited locally with no upstream sync policy.

## Improvement Patterns

- Replace a large root instruction file with a short map plus links to focused docs.
- Convert repeated multi-step prompts into a skill.
- Move package- or subsystem-specific rules closer to that subsystem.
- Add one reliable validation command before adding prose about quality.
- Add scripts for fragile or repeated checks instead of asking agents to improvise.
- Prefer reusing or clarifying existing commands before adding new harness machinery.
- Use `CLAUDE.md` to import `AGENTS.md` when both clients should share the same instructions.
- Keep portable skills under `skills/<name>/` and isolate client-specific install logic.
- Add changed-file validation lanes when full checks are too expensive for every edit.
- Add post-install verification for skill repositories, such as listing installed skills or running a dry-run installer.
- For vendored or generated skills, add sync metadata and tell agents not to edit generated output directly.

## Lightweight Output

For normal requests, keep output short:

```markdown
Verdict:
needed / not needed / hold

Evidence:
- file, command, or observation

Action:
- minimal next change, or none

Stop:
- why this is enough for now
```

Use detailed evidence tables and scores only when the user asks for a comprehensive assessment.

## Reference Implementations

Read these only when designing a similar mechanism:

- Standard validation: [agentskills/agentskills](https://github.com/agentskills/agentskills)
- Thin root and scoped files: [netresearch/agent-rules-skill](https://github.com/netresearch/agent-rules-skill)
- Client adapters: [huggingface/skills](https://github.com/huggingface/skills), [github/spec-kit](https://github.com/github/spec-kit)
- Validation lanes and safety boundaries: [openclaw/openclaw](https://github.com/openclaw/openclaw)
