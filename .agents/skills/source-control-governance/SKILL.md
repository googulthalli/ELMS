---
name: source-control-governance
description: Apply safe, least-privilege governance across Git repositories and hosting platforms, including branches, permissions, review rules, automation, secrets, and release controls.
metadata:
  version: "2.0.0"
  category: source-control
---

# Source Control Governance

## Purpose
Govern repository collaboration without depending on one hosting service. Treat the source-control host as an adapter that provides a subset of common capabilities.

## Inspect before changing
1. Identify the version-control system, hosting platform, repository identity, default branch, visibility, and effective permissions.
2. Inspect branches, tags, remotes, required checks, review rules, ownership files, automation, environments, security policy, and release configuration where accessible.
3. Separate local version-control capabilities from host-specific services such as change requests, branch rules, CI, releases, and secret stores.
4. Record which controls are observed, unavailable, restricted, or unverified.
5. Preserve existing policy; never weaken a protection to make a workflow pass.

## Safe governance
- Prefer least privilege for contributors, agents, tokens, and automation.
- Protect important branches with appropriate review and required checks where the platform supports them.
- Restrict production credentials to approved environments and workflows.
- Review automation permissions and third-party action/plugin/task provenance.
- Keep secrets out of logs, build artifacts, prompts, and source history.
- Use a reviewable change proposal for nontrivial policy changes.
- Document rationale, impact, owner, recovery, and rollback.
- Provide a manual fallback when hosting integration is unavailable.

## Adapter contract
Use abstract operations such as inspect_repository, list_refs, inspect_policy, propose_policy_change, create_review_request, read_check_status, and inspect_release. Map them to the current host only after discovering the available connector/API/CLI. Do not assume operation names or feature parity across hosts.

## Guardrails
Do not change permissions, branch rules, secrets, CI settings, deployment environments, or release configuration without explicit scope and authorization. Never weaken controls to bypass a blocked gate. Report unavailable platform features honestly.
