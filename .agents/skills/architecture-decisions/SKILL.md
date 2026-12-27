---
name: architecture-decisions
description: Evaluate and document software architecture choices, boundaries, dependencies, tradeoffs, quality attributes, and migration paths proportionate to decision impact.
metadata:
  version: "1.0.0"
  category: architecture
---

# Architecture Decisions

## Objective
Make evidence-based architecture decisions and preserve their rationale.

## Procedure
1. Frame decision, context, constraints, and deadline.
2. Identify quality attributes: correctness, security, privacy, reliability, performance, accessibility, maintainability, portability, cost, operability.
3. Map current components, dependencies, data flows, trust boundaries, ownership.
4. Generate viable alternatives, including do nothing and incremental evolution.
5. Compare against explicit criteria; distinguish evidence from estimates.
6. Consider failure modes, scale limits, lock-in, migration, rollback, observability, maintenance.
7. Prefer the least complex design that satisfies requirements.
8. Record durable decisions as ADRs.

## Guardrails
ADR: title/status/date/owners; context/problem; drivers/constraints; options; decision/rationale; consequences; security/privacy/reliability; migration/rollback; evidence/revisit triggers. Avoid hypothetical-scale architecture, unnecessary dependencies, and presenting preference as fact.
