---
name: verification-loop
description: Verify a completed change using real build, type, lint, test, contract, security and diff checks, recording exact results and limitations.
license: MIT
metadata:
  version: "1.0.0"
  profile: core
  category: quality
  risk: safe
---

# Verification Loop

## When to Use
- After meaningful code/config changes.
- Before marking a PR ready, merging, packaging or releasing.
- When a completion claim needs evidence.

## When Not to Use
- Pure exploration; use repository discovery.

## Procedure
1. Read repo instructions and identify actual checks configured for this stack/change.
2. Confirm checkout/worktree; record baseline and status.
3. Inspect diff and affected packages/interfaces/migrations.
4. Run checks in dependency order: format/lint, type/static, targeted tests, wider tests, contract/schema, security/dependency, build/package as applicable.
5. Record exact command, environment, exit code and result; save full logs.
6. Record passed/failed/skipped counts and scanner scope. State blocked/unavailable/not applicable.
7. Inspect tests/scripts for bypassed or weakened checks.
8. Re-run affected checks after fixes.
9. Verify artifact/revision identity for package/release.

## Evidence Rules
Existing test file is not execution evidence. Agent prose is not proof. CI must match exact head commit and workflow. Scanner zero means zero findings within its scope. Skipped is not pass.

## Outputs
Verification report with commit, commands, exit codes, test counts, evidence, skipped/blocked checks, limits and disposition.

## Stop Conditions
Stop on mandatory failures, suspicious test edits, wrong environment, production test data, missing artifact identity or unexplained CI status. Do not disable gates to proceed.
