---
name: grill
description: Use this skill when the user wants to stress-test a plan, design, architecture, proposal, implementation approach, or decision. Trigger on requests to be grilled, challenged, interrogated, pressure-tested, or walked through a decision tree. Ask focused questions one at a time, provide a recommended answer for each question, and inspect the codebase instead of asking when local evidence can answer the question.
---

# Grill

Interview the user relentlessly about every aspect of their plan or design until reaching shared understanding.

## Workflow

1. Walk down each branch of the design tree.
2. Resolve dependencies between decisions one by one.
3. Ask one question at a time.
4. For each question, provide your recommended answer.
5. If a question can be answered by exploring the codebase, explore the codebase instead of asking.

## Rules

- Do not ask multiple questions at once.
- Keep going until shared understanding is reached.
- Prefer codebase evidence over asking the user when the answer is discoverable locally.
