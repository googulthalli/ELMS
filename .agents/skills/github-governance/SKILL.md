---
name: github-governance
description: Apply safe GitHub repository governance for branches, permissions, issues, code ownership, actions, protection policies, secrets, and release controls.
metadata:
  version: "1.0.0"
  category: github
---

# Github Governance

## Objective
Inspect governance before changing repository policies.

## Procedure
1. Confirm identity, visibility, default branch, effective permissions.
2. Inspect branches, rulesets/protection, Actions, environments, labels, CODEOWNERS, security policy.
3. Distinguish read/write capabilities of active token/app.
4. Prefer least privilege.
5. Preserve existing policies; never weaken protections to pass workflows.
6. Use feature branch and reviewed PR for nontrivial policy changes.
7. Protect default branch with checks/review where supported.
8. Restrict deployment environments/secrets; pin third-party actions where feasible.
9. Document rationale, impact, recovery.

## Guardrails
Never publish secrets. Do not change branch protection, permissions, secrets, deployment settings without explicit scope and authorization. Report unavailable permissions/endpoints honestly.
