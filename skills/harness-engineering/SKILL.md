---
name: harness-engineering
description: Use this skill when the user wants to evaluate or improve a repository's AI agent harness. Applies to agent-facing instructions such as AGENTS.md, CLAUDE.md, skills, scoped rules, setup and validation commands, MCP/tool configuration, CI feedback loops, observability, stated guarantees versus actual enforcement, state and isolation for long-running or concurrent work, and client-neutral packaging. Trigger on harness engineering, agent workflow quality, prompt/context architecture, skill organization, or whether a repo is ready for reliable agent work.
argument-hint: "[evaluate|fix|prune] <target>"
---

# Harness Engineering

## Goal

Evaluate whether a repository's agent harness is appropriate, then improve it when the user asks for changes or when the task clearly calls for implementation.

Treat "harness" as the repository-level system that lets agents work reliably: persistent instructions, progressive context loading, local setup, tools, validation loops, observability, accurate claims about enforcement, safety boundaries, and—when applicable—state, isolation, and recovery for autonomous work.

Default to no-change triage. Only edit files when the user asks to improve, fix, prune, or otherwise clearly requests implementation.

## Source Principles

- Humans steer, agents execute: prefer clear intent, reliable environments, and feedback loops over asking agents to "try harder".
- Prefer objectives and mechanically verifiable invariants over rigid step sequences; reserve prescriptive procedures for fragile or safety-critical operations.
- Treat every claimed guarantee as a contract: verify its enforcement mechanism and exact coverage instead of trusting prose.
- When agents may run concurrently or for long periods, make mutable state task-scoped and make retry, recovery, cancellation, and cleanup safe and observable.
- Give agents a map, not a huge manual: keep always-loaded files concise and move task-specific procedures into skills, rules, scripts, or references.
- Make repository state legible to agents: expose setup, tests, UI state, logs, metrics, and common workflows through commands or scripts the agent can run.
- Use progressive disclosure: keep high-level guidance always visible; load detailed procedures only when relevant.
- Avoid duplicated or contradictory instruction files across clients.
- Prefer thin root instructions plus scoped files: broad defaults belong at the root, subsystem rules belong near the subsystem, and repeated procedures belong in skills or scripts.
- Keep client adapters separate from portable harness content: copy/sync/install logic can name clients, but canonical skills and shared instructions should not depend on one client unless the repository is intentionally client-specific.
- Reuse or clarify existing harness pieces before adding new files, tools, rules, or workflows.
- Prefer deletion, consolidation, and pruning when instructions or checks have become stale, duplicated, or overgrown.

For the detailed rubric and source notes, read [references/harness-rubric.md](references/harness-rubric.md) when doing a non-trivial evaluation.

## Workflow

1. Identify the target harness scope.
   - Check for `AGENTS.md`, `CLAUDE.md`, `README.md`, `.claude/rules/`, `.claude/skills/`, `skills/`, `.github/workflows/`, setup scripts, package scripts, test commands, MCP/tool configs, workflow or orchestration specs, shared service configuration, and docs that agents are likely to read.
   - If the user names specific files, stay scoped to them unless adjacent harness files are required to understand precedence or duplication.

2. Classify each artifact by purpose.
   - Always-loaded context: repository instructions, coding standards, setup commands, validation expectations.
   - On-demand context: skills, rules, playbooks, references, templates.
   - Deterministic execution: scripts, test commands, CI jobs, linters, formatters.
   - Environment and tool access: MCP servers, browser or UI automation, local services, logs, metrics, secrets handling.
   - Agent execution lifecycle: task state, workspaces or worktrees, concurrency, retries, cancellation, handoff, and cleanup.

3. Collect evidence before judging.
   - Prefer executed commands, test results, CI results, logs, and reproduced observations.
   - Use configuration, code, schemas, and workflow files as structural evidence.
   - For claims such as "canonical", "validated", "generated", "synced", or "isolated", trace the exact enforcing code, configuration, or check and its covered scope.
   - Distinguish full, partial, conditional, and unverified enforcement.
   - Treat docs, specs, plans, and review notes as weaker evidence unless backed by checks or observed use.
   - Do not fill gaps with guesses; mark them unknown.

4. Evaluate against the rubric.
   - Context economy: concise always-loaded files; no giant manuals in startup context.
   - Intent and invariants: clear outcomes, boundaries, and success conditions without unnecessary micromanagement of model reasoning.
   - Precedence and deduplication: clear import/override story; no conflicting instructions.
   - Task routing: multi-step procedures live in skills or scripts, not generic instruction files.
   - Scoped guidance: package- or subsystem-specific instructions are close to the relevant files.
   - Claims and enforcement: documented guarantees match the actual mechanism and coverage.
   - Validation loop: agents can run the right checks and know which checks matter.
   - Legibility: agents can inspect app state, failures, logs, generated outputs, or UI behavior without human copy/paste.
   - Autonomy, state, and isolation: when relevant, concurrent or long-running work cannot corrupt shared state and can recover safely.
   - Safety: destructive operations, secrets, external writes, deploys, and dependency changes have explicit guardrails.
   - Portability: vendor-specific details are isolated to adapters when the repository aims to be client-neutral.

5. Report findings before changing files when the user asks for assessment only.
   - Lead with gaps that cause unreliable agent behavior.
   - Use concrete file references and describe the practical failure mode.
   - Separate "must fix", "should improve", and "optional polish" when the list is long.
   - Avoid score tables or maturity models unless the user explicitly asks for a comprehensive assessment.

6. Improve the harness when requested.
   - Make the smallest edits that improve reliability.
   - Prefer moving detail to narrower-scope files over expanding always-loaded instructions.
   - Prefer idempotent generators or scripts for harness files that are repeatedly regenerated.
   - Add or update validation commands only when they are actually runnable in the repository.
   - Keep client-neutral repositories client-neutral; put client-specific guidance only in install/copy adapters or client-specific files.
   - For prune requests, remove or consolidate stale paths, nonexistent commands, duplicated rules, obsolete workaround notes, and unused harness files only when evidence supports removal.

7. Validate.
   - Run repository harness validation scripts when present.
   - For Agent Skills repositories, run the local skill validator if available.
   - When changing harness behavior and a representative failure case exists, replay the smallest relevant task or artifact when the cost is reasonable.
   - If a standard Agent Skills validator such as `skills-ref validate` is already installed or explicitly requested, use it as an additional check.
   - If a command cannot be run, state exactly why and what remains unverified.

## Output Shape

For default evaluation:

```text
Verdict:
needed / not needed / hold

Evidence:
- file, command, or observation

Action:
- minimal next change, or none

Stop:
- why this is enough for now
```

For an implementation:

```text
Changed
- Files and behavior changed

Validated
- Commands run

Remaining
- Follow-up gaps, if any
```
