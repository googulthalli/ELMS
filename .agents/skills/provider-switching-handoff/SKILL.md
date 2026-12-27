---
name: provider-switching-handoff
description: Preserve project and task continuity when switching model providers, models, IDEs, agent runtimes, sessions, or execution environments.
metadata:
  version: "2.0.0"
  category: continuity
---

# Provider Switching and Context Handoff

## Purpose
Make the repository and explicit handoff artifacts—not a provider's chat history—the source of continuity. The workflow must survive switching between models, services, IDEs, agent harnesses, sessions, and local or remote execution environments.

## Before switching
1. Stop at a safe checkpoint. Do not switch during an unrecorded migration, destructive operation, deployment, or partially applied multi-file transformation.
2. Capture repository identity, branch, current commit, working-tree status, changed/untracked files, and whether changes are committed, staged, stashed, or only proposed.
3. Record task goal, scope, non-goals, accepted contract, acceptance criteria, decisions, unresolved questions, and blockers.
4. Record completed steps and evidence, including exact commands, outcomes, failed checks, and checks not run.
5. Identify the next safe action and any actions explicitly prohibited pending owner approval.
6. Record relevant paths and source references. Include only minimum context; do not paste large files when a path and focused excerpt suffice.
7. Update the durable session handoff using docs/agent-skills/templates/SESSION_HANDOFF.template.md.

## After switching
1. Run agent-runtime-discovery again. A new provider or IDE may not have the same tools, permissions, repository mount, network, context window, or model capabilities.
2. Read repository instructions and the latest handoff. Verify branch, commit, status, and changed files against the handoff; never trust stale chat text over actual repository state.
3. Re-run targeted checks when the runtime, environment, dependencies, or artifacts may differ.
4. Ask the coordinator to acknowledge inherited contract, blockers, and stop conditions before making changes.
5. Continue from the next safe action. Do not repeat completed work unless verification shows it is necessary.

## Handoff packet requirements
- Project/repository identity and location; task name, owner, status, priority, and scope.
- Current branch and commit; worktree state; changed, untracked, staged, and committed paths.
- Contract and acceptance criteria; decisions and rationale.
- Tests/checks with exact commands and evidence; known failures, uncertainty, and unverified areas.
- Security/data handling constraints; required capabilities and verified capability profile.
- Next safe action; approval gates and prohibited actions.

## Switching triggers
Use when changing model, inference provider/gateway, IDE/editor, agent harness, session, execution environment, or delegation strategy; when context is nearing its effective limit; or when handing work to another person or agent.

## Guardrails
Never place credentials, secret values, private keys, or session cookies in the handoff. Do not assume the next runtime can access the same filesystem or tools. Do not claim continuity until the new runtime verifies repository state. A provider change must not reset project constraints or bypass approvals.
