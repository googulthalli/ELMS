---
name: security-privacy-review
description: Review trust boundaries, authentication, authorization, data handling, secrets, dependencies, tool permissions, supply-chain and destructive operations.
license: MIT
metadata:
  version: "1.0.0"
  profile: core
  category: security
  risk: critical
---

# Security and Privacy Review

## When to Use
- Authentication, authorization, sessions, tenant isolation, secrets, crypto, payments or sensitive data involved.
- New dependency, action, MCP server, plugin, script, external tool or agent permission.
- Security incident, release hardening or data exposure risk.

## When Not to Use
- Low-risk docs-only change with no security/data/tool implications; still follow repo policy.

## Procedure
1. Identify assets, actors, entry points, trust boundaries, data flows and privileges.
2. Classify data and collection, transmission, storage, retention, deletion and third-party processing.
3. Threat-model relevant abuse cases with a proportionate method.
4. Check auth, tenant isolation, validation, encoding, logs, rate limits, error leakage and replay/idempotency.
5. Inspect secrets/token scopes, workflow permissions, network access, scripts, package sources, hooks and privileged commands.
6. Review dependencies/provenance/lock integrity/licence/vulnerabilities/lifecycle scripts/transitive risk.
7. Distinguish scanner findings from confirmed issues; record scope and evidence.
8. Propose minimal mitigations and test security boundaries.
9. Record residual risk, compensating controls and owners.

## Hard Boundaries
Never ask for or print secret values. No production credentials in skill/eval sandboxes. No intrusive testing without explicit target/scope authorization. Do not send private code/data to third parties without permission. Do not alter repo/production/security policy without human authorization.

## Outputs
Threat/risk summary, trust boundary map, findings/evidence, scanner scope, mitigations, tests, residual-risk register and owner.

## Stop Conditions
Stop on suspected credential exposure, unauthorized access, unclear data permission, unexpected egress, destructive behavior or missing authorization.
