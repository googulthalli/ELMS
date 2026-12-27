---
name: source-control-governance
description: Audit and govern version-control repositories and hosting platforms across branches, permissions, review rules, automation, secrets, environments, checks and release controls.
license: MIT
metadata:
  version: "1.1.0"
  profile: core
  category: source-control
  risk: critical
---

# Source Control Governance

## When to Use
- Preparing repository for governed agentic contribution or auditing controls.
- Reviewing branch rules, permissions, reviews, ownership, CI, secrets, environments or releases.
- Moving between source-control hosts.

## When Not to Use
- Routine local commits or PR authoring with no policy impact.

## Procedure
1. Identify VCS, host, repository, visibility, default branch, permissions and admin interface.
2. Inspect refs/remotes and host rules, merge policy, required checks, CODEOWNERS/owners, workflows, environments, security and release controls.
3. Separate local settings from host-only controls. Mark each verified, absent, restricted or unverified.
4. Identify supported governance features; do not assume parity across hosts.
5. Define smallest coherent source of policy and resolve contradictions.
6. Apply least privilege to people, agents, tokens, automation and runners.
7. Ensure required checks run on relevant events and fail closed; derive names from actual runs, not guesses.
8. Protect secrets from untrusted branches/forks/agents.
9. Establish independent review/ownership for sensitive paths.
10. Test enforcement with safe non-production change.
11. If host APIs/admin permissions unavailable, document gaps and prepare owner-operated checklist.
12. Record rationale, owner, migration, rollback and evidence.

## Adapter Boundary
Use generic inspect_policy/list_refs/check_access/propose_policy/inspect_release operations and map to the active host after discovery.

## Outputs
Governance audit, settings matrix, risks, policy proposal, approvals, enforcement evidence, rollback and manual fallback.

## Human Boundary
Do not change permissions, branch rules, secrets, CI, deployment or release policy without explicit authorization. Never weaken controls to make agent workflows pass.
