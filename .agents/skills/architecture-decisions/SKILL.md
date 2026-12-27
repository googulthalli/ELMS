---
name: architecture-decisions
description: Evaluate architecture options, trade-offs, build-versus-buy choices, boundaries, reversibility and operational consequences; record material decisions. Use when a design choice crosses module/service boundaries or affects cost, security, reliability, compatibility or long-term maintenance.
license: MIT
metadata:
  version: "1.0.0"
  profile: core
  category: architecture
  risk: safe
---

# Architecture Decisions

## When to Use
- A decision crosses module/service boundaries or materially affects reliability, cost, security, portability or maintenance.
- Multiple plausible designs exist and the trade-offs matter.
- A new dependency, service, database, framework, protocol or platform is proposed.

## When Not to Use
- Mechanical refactoring or a low-impact implementation choice already governed by repository conventions.

## Procedure
1. State the decision and why it matters. Identify constraints from the spec and current architecture.
2. Inspect existing patterns and dependencies before proposing something new.
3. Compare at least two viable options, including do nothing/use existing capability where relevant.
4. Evaluate correctness, complexity, performance, security, failure behavior, compatibility, observability, skills required, cost, lock-in and operations.
5. Identify irreversible or expensive-to-reverse aspects. Prefer an experiment, adapter or staged migration when uncertainty is high.
6. Consider failure states, degraded mode, backup/recovery, data migration and rollback—not just the happy path.
7. Select the simplest sufficient option. State what was rejected and why.
8. Record a concise ADR: status, context, decision, alternatives, consequences, validation and review triggers.
9. Define architecture fitness checks or contract tests only for properties that need continuing enforcement.

## Review Standard
A decision is not justified by popularity, star counts, vendor claims or an agent's preference. Cite primary documentation and record versions/assumptions for version-sensitive choices.

## Outputs
RFC or ADR; decision matrix; interface/boundary diagram; migration/reversal plan; validation experiment; open risks.

## Human Boundary
Humans approve consequential architecture, cost, data custody, vendor lock-in and risk decisions. Do not commit to a paid service or irreversible platform choice without owner approval.
