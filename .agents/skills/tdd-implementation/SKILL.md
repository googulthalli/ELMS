---
name: tdd-implementation
description: Implement behavior through meaningful tests at agreed public seams, using red-green-refactor where appropriate and protecting test integrity.
license: MIT
metadata:
  version: "1.0.0"
  profile: core
  category: engineering
  risk: safe
---

# TDD Implementation

## When to Use
- Reproducible bug needs regression test.
- Non-trivial logic, boundaries, auth, calculations, parsing, serialization, state, idempotency or public contracts change.

## When Not to Use
- Visual exploration before stable design; prototype first.
- Mechanical no-behavior change where existing checks suffice.

## Procedure
1. Read contract, callers, tests and conventions; choose stable public seams.
2. Reproduce baseline and expected result from spec/independent example.
3. Add focused test failing for intended reason.
4. Implement smallest change to pass.
5. Run focused test then affected/dependent checks.
6. Refactor only when justified and behavior unchanged.
7. Add negative, boundary, permission and failure cases as risk requires.
8. Independently inspect tests; weakening/skipping/mocking away assertions needs rationale and review.

## Test Quality
Test observable behavior; expected values must have an independent oracle. Avoid tautologies and mocks inventing dependency behavior. Use synthetic/sanitized fixtures.

## Outputs
Test and implementation diffs, exact commands, before/after evidence and coverage gaps.

## Safety
Never weaken tests to make CI green. Escalate conflicts between behavior and contract.
