---
name: change-request-workflow
description: Prepare, validate, review, and integrate version-controlled changes using the repository host's pull-request, merge-request, patch-review, or equivalent workflow.
metadata:
  version: "2.0.0"
  category: collaboration
---

# Change Request Workflow

## Purpose
Manage review and integration without assuming a particular forge or collaboration platform.

## Before submission
1. Confirm repository identity, source branch, target branch, base commit, and working-tree state.
2. Inspect the complete diff for secrets, generated noise, unrelated changes, missing tests, and documentation gaps.
3. Run required checks and preserve exact evidence.
4. Prepare a change summary: problem, intended behavior, scope, tests, risks, migration, rollback, and known gaps.
5. Discover whether the platform uses pull requests, merge requests, patch submissions, code reviews, or another workflow.
6. Use draft or work-in-progress state when supported and appropriate.

## Review
1. Inspect metadata, complete diff, discussion, inline comments, review decisions, and check status using available tools.
2. Address actionable findings with a change or documented rationale.
3. Re-run affected checks after modifications.
4. Resolve discussion threads only when the underlying concern is addressed.
5. Request appropriate reviewers or owners using the host's supported mechanism.
6. Use an independent reviewer for high-risk changes where feasible.

## Integration
Integrate only when required checks and reviews are satisfied; target branch and latest source revision are verified; conflicts are resolved; migration/release implications are understood; and required owner authorization exists.
Use the repository's accepted integration method. Do not assume merge strategies, approval rules, or APIs are universal.

## Adapter contract
Map abstract operations—open_change_request, inspect_change_request, list_changed_files, read_review_threads, submit_review, inspect_checks, update_branch, and integrate_change—to the discovered platform interface. If no integration tool is available, prepare a human-executable patch and review summary.

## Handoff
Report the change-request URL or local patch reference, source/target revision, changed paths, check evidence, outstanding reviews, integration status, and known risks.

## Guardrails
Opening a review request is not permission to integrate. Never merge or push to protected branches without required authorization.
