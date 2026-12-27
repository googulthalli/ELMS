---
name: incremental-implementation
description: Deliver multi-file changes through thin, independently verifiable slices that keep the system buildable and reviewable.
license: MIT
metadata:
  version: "1.0.0"
  profile: core
  category: engineering
  risk: safe
---

# Incremental Implementation

## When to Use
- Feature spans modules/layers; task has multiple slices; change is uncertain or high risk.

## When Not to Use
- Single-file, single-function low-risk change.

## Core Invariant
Each increment is independently verifiable, attributable, reviewable and revertible where practical.

## Procedure
1. Confirm baseline, spec, task boundary, contract and tests.
2. Select smallest complete slice that adds value or retires uncertainty.
3. Prefer vertical slices; freeze interface contracts before parallel producer/consumer tasks.
4. Implement one logical change; keep project buildable.
5. Run focused tests and relevant regressions immediately.
6. Inspect diff for unrelated changes, generated noise, secrets, weakened tests and contract drift.
7. Commit/review per repository workflow and human gates.
8. Integrate frequently; split or explain oversized work.
9. Update docs/contracts/state when behavior changes.
10. Proceed only after current slice passes or a documented exception is accepted.

## Outputs
Increment log with intent, paths, evidence, risks and next slice.

## Boundaries
Do not treat fixed line/branch limits as universal. Avoid concurrent edits to shared files without ownership.
