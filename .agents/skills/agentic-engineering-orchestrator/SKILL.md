---
name: agentic-engineering-orchestrator
description: Select and coordinate the smallest reliable workflow for a software task, route it to relevant skills, establish human gates, and track evidence. Use when a request has multiple stages, risks or dependencies, or when choosing a workflow or skill sequence is not obvious.
license: MIT
metadata:
  version: "1.0.0"
  profile: core
  category: orchestration
  risk: safe
---

# Agentic Engineering Orchestrator

## Purpose
Select the correct workflow and the smallest useful set of skills. Coordinate work without turning every request into a multi-agent project. This skill governs process selection; it does not replace product, architecture, security, or release authority.

## When to Use
- A task has multiple stages, deliverables, risks, or dependencies.
- The request could be a feature, bug, research task, repository rescue, migration, release, incident, or skills/tool installation.
- It is unclear which specialist skills should be activated.

## When Not to Use
- A simple factual question, one-line edit, or mechanical operation with no meaningful risk.
- A workflow already explicitly selected and bounded by the user.

## Procedure
1. **Classify the task.** Identify its starting point and desired outcome. Common entry paths: idea/product discovery; new feature; bug/defect; repository audit/rescue; security/dependency response; architecture change; data migration; release; production incident; external tool/skill intake; project retirement.
2. **Inspect before asking.** Read repository instructions, relevant specs/contracts, current project state, and existing scripts. Do not ask the user for facts already available in the repository or conversation.
3. **Discover the active environment.** If the model, provider, IDE, harness, session, tools, or execution environment is new or has changed, use agent-runtime-discovery. Do not infer capabilities from product names.
4. **Select skills minimally.** Start with one agent and the smallest relevant skill set. Add a specialist only when it supplies a distinct capability. Do not activate every skill just in case.
5. **Bound the task.** State issue/story, baseline, target outcome, permitted scope, exclusions, dependencies, expected artifacts, verification, stop conditions, and human approvals.
6. **Build a task graph only when needed.** Represent dependencies explicitly. Parallelize only independent tasks with non-overlapping ownership or stable interfaces. Assign one integration owner.
7. **Route models and tools by capability.** Use model-tool-routing where choice matters. A model provider and a coding harness are separate layers; neither implies the other's capabilities.
8. **Set review depth by risk.** Tiny: focused check. Small: focused tests and review. Large: staged gates, independent review and evidence. Critical: explicit owner gates, backup/recovery, security/privacy review and rollback.
9. **Execute in reviewable increments.** Preserve user changes. Avoid unrelated refactors. Record decisions and blockers as repository artifacts.
10. **Verify against acceptance criteria.** Use verification-loop. Distinguish passed, failed, blocked, not run and unverified.
11. **Switch safely.** Before a provider, model, IDE, runtime, or session change, use provider-switching-handoff and verify state after switching.
12. **Close with a handoff.** Report outcome, changed paths, tests actually run, evidence, residual risks, decisions, deployment/migration status and next action.

## Skill Selection Principles
- Do not invoke a skill merely because its name sounds relevant; check its trigger and use its unique procedure.
- Do not activate two skills that duplicate the same work unless a clear interface exists.
- Prefer a specialist only where it contributes a distinct domain or risk control.
- Keep core workflow vendor-neutral. Runtime-specific paths and invocation syntax belong in adapters.
- Skills are instructions, not proof that a host loaded or executed them.

## Outputs
A bounded workflow; selected skills and rationale; task graph where needed; gate/evidence ledger; changed artifacts; and truthful completion report.

## Human Approval Boundaries
Require explicit owner approval for production deployment, destructive operations, schema/data migrations, credential rotation, external spend, permission/policy changes, public release, and other irreversible or consequential actions.
