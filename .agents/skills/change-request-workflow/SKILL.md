---
name: change-request-workflow
description: Prepare, validate, review and integrate version-controlled changes using the active repository host's pull request, merge request, patch review or equivalent workflow.
license: MIT
metadata:
  version: "1.1.0"
  profile: core
  category: collaboration
  risk: critical
---

# Change Request Workflow

## When to Use
- Submitting a reviewable change to a shared repository.
- Coordinating comments, checks, approvals and integration.

## When Not to Use
- A local-only experiment with no review gate.

## Procedure
1. Discover version control, host, repository identity, refs and permissions.
2. Inspect working tree, full diff, generated files, secrets, unrelated changes and missing tests/docs.
3. Read repository contribution/review rules. Never weaken required checks.
4. Run applicable checks and record exact commands, outcomes and limits.
5. Prepare summary: problem, behavior, scope, criteria, checks, risks, migration, rollback and gaps.
6. Submit via the host's supported method; otherwise prepare a patch and human review package.
7. Inspect full diff, comments, approvals, checks, conflicts, target and source revision.
8. Address findings; rerun affected checks; resolve threads only when addressed.
9. Integrate only after required reviews/checks, conflict resolution, current target/source verification and explicit authorization.
10. Verify resulting state and report revision and post-integration checks.

## Adapter Boundary
Map generic operations (open/inspect change request, list changed paths, read review threads, submit review, inspect checks, update branch and integrate) to the discovered host. Feature parity is not assumed.

## Outputs
Review URL or patch; source/target refs; changed paths; check evidence; unresolved findings; approvals; integration state; risks and rollback.

## Human Boundary
Opening a review request is not permission to merge. Never integrate protected refs without required checks, review and authorization. Do not self-approve consequential changes as the only reviewer.
