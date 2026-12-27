---
name: debugging-root-cause
description: Diagnose defects from reproducible evidence, isolate the first incorrect layer, test falsifiable hypotheses and add regression protection.
license: MIT
metadata:
  version: "1.0.0"
  profile: core
  category: engineering
  risk: safe
---

# Debugging and Root Cause

## When to Use
- Reproducible defect, test/CI failure or production symptom.
- Previous fixes fail or regressions accumulate.

## When Not to Use
- Conceptual explanation with no defect to diagnose.

## Procedure
1. Preserve baseline; capture error, logs, commit, environment, command, input and expected/actual behavior.
2. Reproduce the smallest deterministic failure.
3. Locate the first incorrect boundary, not only the visible symptom.
4. Form one falsifiable hypothesis at a time and identify confirming/disproving evidence.
5. Inspect callers, dependencies, state, error paths, config and recent changes.
6. Use smallest diagnostic probe; avoid changing several variables at once.
7. Fix root cause within scope; avoid adjacent rewrites.
8. Add regression test/assertion.
9. Run target and dependent tests; inspect diff/logs.
10. Record cause, contributing conditions, correction and residual risk.

## CI Failures
Distinguish code failure, infrastructure, dependency/network failure, flakiness, configuration drift and missing prerequisite. Infrastructure failure is not a passing test.

## Outputs
Reproduction; evidence; hypothesis results; root cause; fix; regression test; verification record.

## Stop Conditions
Stop speculative patching when a hypothesis is disproved. Escalate if diagnostics risk production data, credentials or external services.
