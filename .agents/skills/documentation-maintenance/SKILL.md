---
name: documentation-maintenance
description: Create and maintain accurate README, architecture, API, onboarding, runbook, ADR and release documentation from verified repository behavior.
license: MIT
metadata:
  version: "1.0.0"
  profile: specialist
  category: documentation
  risk: safe
---

# Documentation Maintenance

## When to Use
Code/contracts change setup, interfaces, user workflows, deployment, troubleshooting or support; docs are stale or contradictory.

## When Not to Use
No documentation impact and current docs remain accurate.

## Procedure
1. Identify reader and task: install, operate, integrate, troubleshoot, contribute, audit or decide.
2. Inspect code/scripts/schemas/workflows; document actual behavior, not intent alone.
3. Maintain one authoritative home per fact; link rather than duplicate.
4. Separate stable references from task/run artifacts.
5. Update README/onboarding, API docs, ADRs, runbooks and release notes according to impact.
6. Include prerequisites, exact tested commands, expected outputs and limitations.
7. Validate links, snippets, paths, generated docs and versions.
8. Avoid unsupported compatibility/security/compliance/performance claims.
9. Keep documentation progressive and navigable.

## Outputs
Updated docs, rationale, tested commands, link validation and known gaps.

## Safety
Do not publish secrets, personal data or unreleased security details. Check inbound/external references before deleting documentation.
