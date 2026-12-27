---
name: verification-loop
description: Prove a change satisfies acceptance criteria through risk-based tests, static checks, artifact inspection, and truthful evidence reporting.
metadata:
  version: "1.0.0"
  category: verification
---

# Verification Loop

## Objective
Turn acceptance criteria into traceable evidence.

## Procedure
1. Map each criterion to verification steps.
2. Select checks by change surface/risk: unit, integration, contract, e2e, typecheck, lint, build, security, migration, accessibility, performance.
3. Run focused checks then required broader suite.
4. Record exact commands, environment, exit codes, counts, skips, artifacts.
5. Inspect generated output when artifact correctness matters.
6. Verify negative/failure paths.
7. Review diff/status for unintended outputs.
8. Mark each criterion pass/fail/unverified.
9. Never reinterpret a failure as success because another check passed.

## Guardrails
Evidence receipt: gate/criterion; command/tool/environment; result/output; artifact or log; reviewer/time if applicable; limitation. Use passed only for executed successful checks; otherwise not run, blocked, or unverified.
