---
name: tdd-implementation
description: Implement behavior with a test-first feedback loop, selecting appropriate unit, integration, contract, property, or end-to-end tests.
metadata:
  version: "1.0.0"
  category: implementation
---

# Tdd Implementation

## Objective
Use tests to define and prove intended behavior.

## Procedure
1. Select one acceptance criterion and narrowest proving test layer.
2. Write a test that fails for the intended reason; rule out setup failure.
3. Implement the smallest change that passes.
4. Run focused test and inspect output.
5. Refactor only while tests remain green and behavior unchanged.
6. Add boundary, negative, auth, concurrency, regression tests as needed.
7. Run adjacent tests.
8. Repeat per observable behavior.

## Guardrails
Do not weaken assertions to pass. Do not mock the behavior under test. Avoid implementation-coupled brittle tests. A skipped test is not passing.
