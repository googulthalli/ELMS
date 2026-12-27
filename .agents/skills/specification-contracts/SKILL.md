---
name: specification-contracts
description: Turn a request into precise, testable requirements and contracts covering behavior, interfaces, data, invariants, errors, security, compatibility, and acceptance criteria.
metadata:
  version: "1.0.0"
  category: requirements
---

# Specification Contracts

## Objective
Prevent implementation from silently filling requirement gaps with assumptions.

## Procedure
1. State user outcome and affected actors.
2. Define in-scope behavior and non-goals.
3. Describe inputs, outputs, state transitions, interfaces, and data ownership.
4. Specify validation, defaults, boundaries, errors, retries, idempotency, and concurrency.
5. State invariants and business rules.
6. Define auth, privacy, retention, audit, and threat boundaries.
7. Specify performance, accessibility, localization, compatibility, and operational constraints.
8. Define observable acceptance criteria.
9. Separate facts from assumptions; identify owner decisions for consequential assumptions.
10. Trace each criterion to implementation and verification.

## Guardrails
Avoid ambiguous adjectives without measurable meaning. Consider empty, malformed, oversized, duplicate, stale, unauthorized, and partial inputs. Make failure behavior explicit. Define formats, units, time zones, encodings, nullability, compatibility, and migration behavior. Security checks must be enforced at authoritative layers.
