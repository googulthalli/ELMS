---
name: github-pr-workflow
description: Prepare, validate, review, and manage GitHub pull requests with traceable changes, checks, risk notes, and explicit merge authorization.
metadata:
  version: "1.0.0"
  category: github
---

# Github Pr Workflow

## Objective
Manage PRs safely from branch preparation through merge handoff.

## Procedure
1. Confirm branch base and working tree.
2. Check diff for secrets, generated noise, unrelated changes, missing tests/docs.
3. Run required checks and record results.
4. Describe problem, solution, scope, tests, risks, migrations, rollback in PR.
5. Use draft when incomplete.
6. Inspect metadata, changed files, diff, comments, threads, CI.
7. Address findings and rerun checks.
8. Resolve threads only when addressed; request reviewers/CODEOWNERS.
9. Merge only with passing checks/reviews, no conflicts, and explicit authorization; verify target and head SHA immediately before.

## Guardrails
Creating a PR is not merging it. Report PR URL, branch, commit, files, checks, reviews, merge state, and risks.
