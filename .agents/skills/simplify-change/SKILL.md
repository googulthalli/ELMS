---
name: simplify-change
description: Reduce unnecessary complexity while preserving exact required behavior, security and operability. Use when a solution may be over-engineered or harder to maintain than the problem requires.
license: MIT
metadata:
  version: "1.0.0"
  profile: specialist
  category: engineering
  risk: safe
---

# Simplify Change

## When to Use
- Proposed solution adds abstractions/dependencies/services/agents without clear need.
- Working code needs a scoped readability improvement.
- Complexity obscures the user's actual requirement.

## When Not to Use
- Code and invariants are not understood.
- A security, accessibility, validation or recovery control is being dismissed as complexity.

## Procedure
1. Understand code, callers, data flow, invariants and reason for existing structure.
2. State outcome and required behavior; distinguish it from hypothetical flexibility.
3. Consider do nothing, existing platform support or removing unnecessary pieces.
4. Compare maintenance costs of code, dependencies, state, configuration, services and operations.
5. Prefer clarity over line count. Keep abstractions that name real concepts or protect boundaries.
6. Keep diff surgical; no drive-by cleanup.
7. Preserve outputs, errors, side effects, ordering, compatibility and edge cases.
8. Add/retain behavior tests and verify.
9. Record trade-offs, limitations and upgrade trigger.

## Non-Negotiable
Never remove required validation, authorization, security, accessibility, integrity, error handling, testing or recovery to simplify.

## Outputs
Complexity assessment, smallest sufficient approach, behavior evidence, omitted options and limits.

## Escalation
Obtain approval if simpler design changes user outcome or increases material risk.
