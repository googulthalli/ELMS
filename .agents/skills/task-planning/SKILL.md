---
name: task-planning
description: Decompose a defined software goal into a dependency-aware, risk-weighted, verifiable task graph with milestones, gates, owners, and rollback.
metadata:
  version: "1.0.0"
  category: planning
---

# Task Planning

## Objective
Turn a contract into a practical execution plan.

## Procedure
1. Start from approved outcome, scope, contract, and criteria.
2. Break work into tasks with one clear result and bounded surface.
3. Record dependencies and critical path.
4. Mark tasks sequential, parallel-safe, or exclusive; never parallelize writes to shared files/resources.
5. Rank by risk and uncertainty, not effort alone.
6. For each task define inputs, paths, output, tests/evidence, owner, dependencies, completion condition.
7. Add gates for sensitive, destructive, migration, release, or production work.
8. Define checkpoints, integration points, rollback/recovery.
9. Include docs, accessibility, observability, operations.
10. Maintain blocker/decision log; re-plan on new evidence.

## Guardrails
Tasks must describe verifiable outcomes, not vague work. Avoid excessive splitting, optimistic hidden estimates, unsupported parallel completion, and bypassing blocked gates.
