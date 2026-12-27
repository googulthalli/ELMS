---
name: incremental-implementation
description: Make narrow, reviewable, reversible changes that follow repository conventions and integrate safely with existing code.
metadata:
  version: "1.0.0"
  category: implementation
---

# Incremental Implementation

## Objective
Implement one coherent slice at a time.

## Procedure
1. Confirm approved contract and task boundary.
2. Inspect target and adjacent patterns.
3. Identify exact files and behavior.
4. Implement one coherent slice; keep interfaces stable unless contract requires change.
5. Reuse established abstractions; avoid speculative frameworks.
6. Enforce invariants at authoritative layers.
7. Update tests and docs for behavior changes.
8. Review diff for accidental/generated/secret/unrelated content.
9. Run focused checks before expanding scope.
10. Commit only as workflow and authorization permit.

## Guardrails
Never overwrite user changes. Avoid broad unrelated formatting, unrelated cleanup, unjustified dependencies, and undocumented breaking changes.
