---
name: code-review
description: Independently review a proposed diff against its issue, specification, contracts, repository conventions, security and failure modes without implementing the fix.
license: MIT
metadata:
  version: "1.0.0"
  profile: core
  category: quality
  risk: safe
---

# Code Review

## When to Use
- Reviewing a PR, staged diff or agent-generated implementation.
- A consequential change needs fresh-context scrutiny.

## When Not to Use
- The user requests implementation and no review gate is due.

## Reviewer Independence
Review the artifact, contract, issue and evidence. Do not rely on the author's conclusion as proof. Report findings; do not silently fix the reviewed change.

## Procedure
1. Read issue/story, criteria, relevant spec/contract, ADRs and repository conventions.
2. Inspect entire diff and changed callers, tests, fixtures, config, migrations, exports and generated artifacts.
3. Check correctness, edge cases, data integrity, errors, auth boundaries, concurrency, compatibility, performance, observability and accessibility as relevant.
4. Examine tests for independent oracles, assertions, negative coverage and unjustified skips/mocks/suppressions.
5. Identify scope drift, needless abstractions/dependencies and missing docs.
6. Ask adversarial questions about breaking inputs, violated invariants, retries, timeout, partial failure and rollback.
7. Classify findings by severity; include path/line, impact, reasoning and requested evidence/fix.
8. If no findings, state review scope and limitations. No findings is not proof of correctness.

## Fresh-Context Review
Give an independent reviewer the artifact, contract and evidence. Ask for counterexamples and hidden assumptions; reconcile findings against actual context.

## Outputs
Review report with baseline/head, scope, findings, severity, evidence, tests examined and limitations.

## Human Boundary
Human approval follows repository policy and risk. AI review is supplementary, not sole approval for consequential changes.
