---
name: documentation-adr-maintenance
description: Create, review and maintain architecture decision records and technical context without duplicating product specifications or implementation plans.
license: MIT
metadata:
  version: "1.0.0"
  profile: specialist
  category: documentation
  risk: safe
---

# Documentation and ADR Maintenance

## When to Use
- Architectural decisions change technology, data ownership, boundaries, APIs or operations.
- Future maintainers need the rationale behind a non-obvious constraint.

## When Not to Use
- Trivial details or decisions already captured authoritatively.

## ADR Structure
Title/stable ID; status; date/owner; context/constraints; decision; alternatives; consequences; evidence/experiments; review triggers.

## Procedure
1. Search for existing ADRs/contracts.
2. Decide if the choice is material and hard to infer later.
3. Draft rationale and alternatives with evidence.
4. Link specs, contracts, issues, reviews and tests.
5. Submit for review; do not mark proposed decisions accepted before approval.
6. Preserve superseded ADRs and explain transitions.
7. Keep entry-point docs short and link detailed records.

## Outputs
ADR draft/accepted record, references, consequences and review trigger.

## Boundary
ADR = why; product spec = what; contract = allowed behavior/interface; plan = implementation sequence; evidence = what was verified.
