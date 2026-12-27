---
name: specification-contracts
description: Turn approved user intent into testable requirements, acceptance criteria, invariants and machine-readable interface/data contracts.
license: MIT
metadata:
  version: "1.0.0"
  profile: core
  category: requirements
  risk: safe
---

# Specification and Contracts

## When to Use
- New product/feature or material behavior change.
- API, event, schema, public interface, CLI contract, file format or state transition changes.
- Agents may fill gaps with assumptions.

## When Not to Use
- Clear bounded defect; use regression test and update spec only if incomplete.

## Procedure
1. Read approved discovery, conventions, existing contracts and ADRs.
2. State problem/users/outcome, scope, non-goals, constraints and assumptions.
3. Write observable Given/When/Then acceptance criteria.
4. Enumerate normal, invalid, boundary, failure, authorization and recovery behavior.
5. State invariants.
6. Define boundary contracts: types, schemas, nullability, defaults, units, ranges, errors, ordering, idempotency, version and compatibility.
7. Link each critical criterion to verification.
8. Flag unresolved business/privacy/policy ambiguity for owner decisions.
9. Version/review changes; breaking changes require impact/migration analysis.

## Quality Checks
Criteria falsifiable; defaults/units/timezones/errors/ownership explicit; negative/boundary cases considered; tests independent from implementation.

## Outputs
spec, acceptance criteria, invariants, schemas/contracts, requirement-to-test trace and open decisions.

## Human Boundary
Product owner approves behavior; technical owner approves implementation contract. Agent must not silently redefine requirements.
