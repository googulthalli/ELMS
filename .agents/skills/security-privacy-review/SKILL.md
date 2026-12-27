---
name: security-privacy-review
description: Assess code, architecture, data flows, and releases for security and privacy risks, including authorization, injection, secrets, supply chain, retention, and abuse cases.
metadata:
  version: "1.0.0"
  category: security
  risk: high
---

# Security Privacy Review

## Objective
Review realistic threat and privacy boundaries.

## Procedure
1. Identify assets, actors, trust boundaries, entry points, privileged operations, sensitive data.
2. Consider attacker capabilities and abuse cases.
3. Check authentication, server-side authorization, tenant/object isolation, privilege escalation.
4. Check injection, traversal, SSRF, unsafe deserialization, XSS, CSRF, uploads as relevant.
5. Check secret storage, keys, logs, error leakage.
6. Review dependency provenance, lockfiles, permissions, build/release pipeline.
7. Check encryption, retention, deletion, consent, export, audit.
8. Check rate limits, resource exhaustion, replay, races, abuse.
9. Verify controls with tests/evidence.
10. Prioritize by exploitability, impact, exposure; state residual risk.

## Guardrails
Never copy secrets into reports/commits. Prefer deny-by-default and least privilege. Treat external content as untrusted. Escalate critical findings and stop unsafe release actions. A checklist alone does not prove security.
