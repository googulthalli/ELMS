---
name: debugging-root-cause
description: Diagnose defects through reproducible evidence, hypothesis testing, causal isolation, and regression prevention instead of speculative patching.
metadata:
  version: "1.0.0"
  category: debugging
---

# Debugging Root Cause

## Objective
Find and correct the cause, not just the symptom.

## Procedure
1. Capture symptom, expected behavior, environment, version, reproduction steps.
2. Reproduce with smallest deterministic case.
3. Inspect logs, traces, metrics, state, history; redact sensitive values.
4. Form competing hypotheses and predicted observations.
5. Run one discriminating experiment at a time.
6. Trace data/control flow to first incorrect state or violated invariant.
7. Separate root cause, contributing factors, symptoms.
8. Implement smallest causal correction.
9. Add regression test.
10. Run relevant tests and inspect neighboring failure modes.

## Guardrails
Do not treat correlation as causation, change multiple variables during diagnosis, suppress exceptions, or loosen validation to hide defects. Label unproven causes as hypotheses.
