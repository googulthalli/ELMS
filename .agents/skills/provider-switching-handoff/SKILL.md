---
name: provider-switching-handoff
description: Preserve repository and task continuity when switching model providers, model gateways, IDEs, agent harnesses, coding agents, machines, sessions or execution environments.
license: MIT
metadata:
  version: "1.1.0"
  profile: core
  category: continuity
  risk: critical
---

# Provider Switching and Context Handoff

## When to Use
- Moving between inference providers, gateways, models, IDEs, harnesses, machines or sessions.
- Resetting/compacting long context or handing work to another agent/person.

## When Not to Use
- Continuing in same verified runtime with no handoff planned.

## Before Switching
1. Stop at safe checkpoint; do not handoff mid-migration/deployment/destructive operation or unreconciled edit.
2. Record repository identity, directory, branch/ref, base/current commit, worktree state and remotes.
3. Record staged, modified, untracked, generated, committed, stashed and proposed paths separately.
4. Preserve approved goal, scope, contract, acceptance criteria, invariants, decisions and owner constraints.
5. Record completed work and exact evidence: commands, test results, artifacts, reviews, failures and checks not run.
6. Record blockers, assumptions, risks, approval gates and prohibited actions.
7. Record current capability profile and next action's required capabilities; no credentials.
8. Define next safe action precisely with expected result/evidence.
9. Save using SESSION_HANDOFF template and link from canonical project-state doc.

## After Switching
1. Run agent-runtime-discovery in receiving environment.
2. Read repository instructions and latest handoff.
3. Verify repository identity, branch, commit, status and changed paths. Live repository wins over chat notes.
4. Verify actual tools/permissions; state missing capabilities.
5. Re-run targeted checks if environment, dependencies, runtime or generated outputs differ.
6. Acknowledge inherited contract, decisions, risks and stop conditions before writes.
7. Continue from next safe action; repeat completed work only if checks require it.

## Provider-Switch Rules
Preserve task acceptance criteria, approvals, privacy constraints and evidence. Re-evaluate tool calling, context, structured output, quality and quota. Do not assume compatibility or use a provider change to bypass approvals. Keep endpoints/credentials out of handoffs.

## Outputs
Secret-free durable handoff, verified checkpoint, receiving capability profile and continuation decision.

## Stop Conditions
Stop if repository state contradicts handoff, checkpoint is ambiguous, critical artifact missing, policy cannot be preserved or essential capability unavailable.
