---
name: repository-discovery
description: Inspect an unfamiliar or existing repository to establish its true structure, stack, instructions, state, architecture, tests, CI, deployment, and risks before making changes.
metadata:
  version: "1.0.0"
  category: discovery
---

# Repository Discovery

## Objective
Build an evidence-backed model of the repository before proposing or changing it.

## Procedure
1. Confirm repository root, branch, commit, working tree, remotes, and untracked/modified files.
2. Read authoritative instructions first: AGENTS.md, README, CONTRIBUTING, SECURITY, CODEOWNERS, and nested agent instructions relevant to target paths.
3. Inventory files; identify languages, frameworks, package managers, lockfiles, build systems, generated/vendor directories.
4. Inspect manifests/scripts for setup, build, test, lint, typecheck, migrations, and release commands. Do not guess commands.
5. Map entry points, modules, dependency direction, data stores, APIs, jobs, and external services.
6. Inspect tests, fixtures, CI, containers, deployment, environment templates, and observability.
7. Review relevant history; do not infer current behavior from history alone.
8. Identify sensitive boundaries: auth, personal data, secrets, payments, uploads, migrations, integrations.
9. Run safe baseline checks where feasible; record commands, exit codes, limitations.
10. Report evidence and file paths.

## Guardrails
Do not edit during discovery unless asked. Never expose secret values. Do not treat generated output or dependencies as source of truth. A missing README is a finding, not permission to invent requirements.
