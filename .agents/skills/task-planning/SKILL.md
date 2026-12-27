---
name: task-planning
description: Convert an approved outcome into bounded tasks, dependencies, acceptance criteria, risk-first slices and a verifiable task graph.
license: MIT
metadata:
  version: "1.0.0"
  profile: core
  category: planning
  risk: safe
---

# Task Planning

## When to Use
- Task too large for one reviewable increment.
- Multiple modules/interfaces/agents/dependencies involved.
- Order, risk or integration owner unclear.

## When Not to Use
- Trivial change that can be implemented and verified directly.

## Procedure
1. Read spec, contracts, ADRs, baseline and active task state.
2. Define outcome and completion criteria.
3. Identify work packages/dependencies and critical path.
4. Build a task graph when sequencing/parallel work matters; map shared files and integration points.
5. Slice by vertical capability where possible; freeze contracts before parallel producers/consumers.
6. Prove risky unknown assumptions early.
7. Each task needs intent, allowed scope, exclusions, preconditions, inputs/output, tests, dependencies, risk, owner, approvals and stop condition.
8. Estimate ranges and uncertainty, not false precision.
9. Keep mainline buildable and avoid unintegrated branches.
10. Re-plan on new evidence while preserving completed evidence.

## Agent Assignment
One owner per task. Parallelize only independent tasks. Avoid shared-file edits. Delegates return baseline, changed paths, commands/results and limitations.

## Outputs
Plan, task list/graph, risk register, slice sequence, review gates and completion matrix.

## Verification
Every task has observable acceptance condition and evidence source.
