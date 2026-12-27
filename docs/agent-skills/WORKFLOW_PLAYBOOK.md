# Workflow Playbook v2.0.0

## Start of every new environment
agent-runtime-discovery → inspect repository instructions → repository-discovery as needed → update capability profile.

## New feature
agent-runtime-discovery → repository-discovery → specification-contracts → task-planning → model-tool-routing → tdd-implementation → incremental-implementation → verification-loop → independent code-review → change-request-workflow.

## Bug fix
agent-runtime-discovery → repository-discovery → debugging-root-cause → regression test → incremental-implementation → verification-loop → code-review.

## Repository rescue
agent-runtime-discovery → repository-discovery → risk register → architecture-decisions/specification-contracts → staged task-planning → gated implementation → verification-loop → independent review.

## Provider, model, IDE, or agent-runtime switch
provider-switching-handoff → checkpoint repository state → switch environment → agent-runtime-discovery → validate actual branch/commit/worktree and capability differences → continue from the recorded next safe action.

## Architecture change
repository-discovery → architecture-decisions → specification-contracts → migration/rollback plan → implementation → verification → security/reliability review.

## Security response
security-privacy-review → reproduce and scope → contain only with required authorization → mitigate → regression/security verification → incident documentation.

## Release
verification-loop → security-privacy-review when material → change-request-workflow → explicit release authorization → post-release verification.

## Multi-agent / multi-model work
Assign roles by responsibility: coordinator, implementer, reviewer, verifier. Give each worker an explicit contract, owned files, inputs, output format, and verification criteria. Parallelize only independent tasks; one integrator owns shared files. A fresh model is useful for adversarial review but is not automatically independent if it shares the same assumptions or incomplete context.

## Operating rules
- The repository is the continuity anchor; chat history is supplemental.
- Never infer tool capability from model or provider name.
- Do not hardcode provider-specific model IDs, API URLs, prices, quotas, or authentication steps in the core.
- Keep provider and host adapters separate from reusable task skills.
- Re-discover capabilities after changing model/provider, IDE, agent runtime, or execution environment.
- Keep contracts, decisions, gate evidence, and session state in repository artifacts.
- Do not claim unrun tests or unverified host compatibility.
- Merging, deployment, production migration, and destructive operations require explicit authorization.
