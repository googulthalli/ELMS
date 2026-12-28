# ADR-0001 — Preserve the research branch and owner-review boundary

**Status:** Proposed — owner review required  
**Date:** 2026-12-27 — ADR initially authored earlier; exact original creation time unverified; latest evidence correction recorded 2026-12-27T23:04:03Z (UTC).  
**Decision owner:** KVR Studies product owner  
**Repository:** googulthalli/ELMS

## Context

ELMS has a protected integration baseline and a separate research branch carrying the KVR specification corpus. The branch is intentionally isolated pending owner review and integration decision.

Owner-directed content was also merged through **PR #2** before this ADR's first version. PR #2, titled "Revise user roles and add detailed descriptions", was merged at **2026-12-27T18:29:43Z** into `research/learnyst-competitor-product-features-2026-12-27`. Its merge commit is `2508a8940a1686fd7d12e1f4a818858cac2cd68f`. The merge changed the MVP 0/product proposal to make subject-wise packages independently listed and purchasable, while allowing an optional flat multi-subject Mega Bundle. This is owner-direction evidence; it is not a general authorization to expand the MVP beyond those recorded changes.

The prior v4 instructions and this v5 audit round use different access profiles. The builder session used here has repository push/read access and was able to read PR/issue details and issue comments. The separate auditor session reported 403 for PR detail/review reads, issue-comment reads and all writes. These session-specific observations are not contradictory and must not be generalized into a repository-wide access guarantee.

The full 26-domain requirements synthesis remains a local owner-review draft and is intentionally uncommitted. The committed traceability matrix is the review entry point. The full synthesis must be reviewed before it can be considered for consolidation into a canonical product requirements baseline.

## Decision (proposed)

1. Keep `research/learnyst-competitor-product-features-2026-12-27` as the write target for the current documentation work.
2. Do not commit to, cherry-pick into, rebase, force-push or otherwise rewrite `main`.
3. Keep PR #1 OPEN / DRAFT / UNMERGED until the owner makes the explicit integration decision and required review/acceptance gates are satisfied.
4. Keep supporting governance and traceability artefacts clearly labelled DRAFT / PROPOSED / NOT APPROVED where appropriate.
5. Keep the full requirements synthesis uncommitted until the owner reviews it; do not create a competing canonical feature specification.
6. Keep issues #3 (T5), #4 (T6) and #5 (application repository/runtime) as the existing control points; do not create duplicate issues.
7. Do not install packages, run renderers/tests/builds, modify CI, provision cloud resources or implement application code without the relevant written owner authorization.
8. Record moving repository evidence as timestamped snapshots tied to the parent commit; do not present a count or SHA from an earlier commit as a live value.

## Alternatives considered

| Alternative | Disposition | Reason |
|---|---|---|
| Directly repair `main` | Rejected | Would bypass the existing PR history and owner-controlled integration. |
| Merge PR #1 now | Not an agent decision | Integration is owner-controlled; PR remains draft and evidence/review gates are incomplete. |
| Rebase or force-push the research branch | Rejected | No need; the recorded compare has zero commits behind and preserves reviewed ancestry. |
| Commit the full synthesis immediately | Deferred | Owner has not yet reviewed it; the traceability matrix is the review entry point. |
| Treat the stack proposal and requirements files as approved implementation contracts | Rejected | Issue #5 has not identified the app repository/runtime; files remain proposals only. |
| Create a new application repository | Not authorized | Issue #5 requires the owner to identify the canonical repo or explicitly authorize creation. |

## Consequences

- The product/contract corpus remains reviewable and isolated from protected `main`.
- Historical baseline and branch facts are tied to explicit commit snapshots; refresh them only by recording a new snapshot.
- PR #2's owner changes are retained as part of the product authority trail.
- Stack and requirements artefacts remain proposals, not dependency manifests for an actual app.
- Platform-specific implementation remains blocked by issue #5.
- The owner can review the traceability matrix and complete synthesis before accepting a consolidated requirements baseline.

## Evidence and references

The following are **frozen evidence snapshots**, not claims about the current live repository state. Each snapshot records the observation time in UTC and the commit whose tree was inspected.

| Evidence | As-of UTC | Parent commit / object | Observation |
|---|---|---|---|
| Protected main baseline | date unverified | main `7bc6daeea484d91a2ad0d8eb0d171aac1a7f08af` | Default branch; contains both one-byte TEMP files listed below and the misspelled legacy directory. |
| Research branch baseline before ADR refresh | date unverified | parent `24ce7980389c80b691216cde2c1f2c2b57ac885b` | 66 commits ahead / 0 behind main; merge base was main tip; PR #1 was OPEN / DRAFT / UNMERGED. |
| First ADR refresh | date unverified | parent `148cc4b74a0d4254a48bcb5e4bd2ae9228a386db` | Corrected the earlier 65-ahead/148cc4b snapshot to the then-current 66-ahead/24ce798 snapshot. |
| Second ADR refresh | date unverified | parent `3ad71e55258384a618e58dbfb0ce8ba4070c03d3` | Refreshed after the prior ADR commit; the commit containing this ADR itself advances the branch again. |
| Owner PR #2 | 2026-12-27T18:29:43Z | merge commit `2508a8940a1686fd7d12e1f4a818858cac2cd68f` | Merged into research branch; independently saleable subject packages + optional flat Mega Bundle included in the product proposal. |
| Main TEMP inventory | date unverified | main `7bc6daeea484d91a2ad0d8eb0d171aac1a7f08af` | `IDEATION/TEMP` and `IDEATION/AGENTS PROPSED PRODUCT OVERALL FEATURES/TEMP`; both are one-byte files. |
| CI evidence at prior research head | date unverified | `3ad71e55258384a618e58dbfb0ce8ba4070c03d3` | No check runs were returned for the audited head; this is not a passing CI result. |
| Round-7 independent verification | 2026-12-27T22:52:35Z | parent `39daede249e1faa77e6c00b0f148622db81b1098` | Verified 72 ahead / 0 behind; one-file commit; PR #1 OPEN/DRAFT/MERGEABLE; KaTeX/Commander/NumPy/Valkey facts re-checked. **No CI exists** per the audit's repository-tree/Actions evidence; `main` ruleset requires PRs but has 0 approvals and no required checks; research branch unprotected. Historical register/ADR timestamps in earlier rows are corrected to `date unverified` where exact times cannot be reconstructed. See `docs/audits/ROUND7_REPORT_VERIFICATION_2026-12-27.md`. |

**Snapshot rule:** every live verification must record its UTC observation timestamp and the exact parent/head SHA inspected. An ADR update is itself a commit and therefore advances the branch beyond the parent snapshot it documents; never write the resulting commit's own SHA into its pre-commit parent evidence row. The next audit should append a new row rather than silently rewriting history.

**Main TEMP paths:**

- `IDEATION/TEMP`
- `IDEATION/AGENTS PROPSED PRODUCT OVERALL FEATURES/TEMP`

**Links:** [PR #1](https://github.com/googulthalli/ELMS/pull/1) · [PR #2](https://github.com/googulthalli/ELMS/pull/2) · [Issue #3](https://github.com/googulthalli/ELMS/issues/3) · [Issue #4](https://github.com/googulthalli/ELMS/issues/4) · [Issue #5](https://github.com/googulthalli/ELMS/issues/5)

**Repository skills:** `.agents/skills/documentation-adr-maintenance/SKILL.md`, `.agents/skills/source-control-governance/SKILL.md`, `.agents/skills/repository-discovery/SKILL.md`.

## Review triggers

Revisit this ADR when the owner decides on PR #1 integration, identifies the application source repository, changes MVP scope, or authorizes application implementation / Phase B execution.

## Session branch provenance — PR #7

PR #7 was prepared on working branch `arena/round8-date-provenance-2026-12-27`, based on `research/learnyst-competitor-product-features-2026-12-27` at parent `0dbba5eeb1cf17bda5a773d70a1a245a24192e29`. The prior Round-7 independent audit was performed on `arena/8a269268-elms` and inspected the research branch at `39daede249e1faa77e6c00b0f148622db81b1098`. These are different session branches and observations. Do not attribute commits or writes from one branch/session to the other. PR #7 is an owner-review proposal; neither this ADR nor its branch name grants merge authority.

## Round-8 provenance correction — 2026-12-27T23:04:03Z (UTC)

This addendum records a correction to date provenance, not a change to the proposed source-control decision.

- The `2026-12-28T00:00:00Z` timestamps in the earlier frozen rows were placeholders and cannot be substantiated from the retained records. They are now marked `date unverified`; their associated historical branch/commit facts remain tied to their exact recorded SHAs and are not discarded.
- The Round-7 independent audit's observation timestamp `2026-12-27T22:52:35Z` is retained because it is present in that audit record and is now tied to the verified parent commit and the actual merge commit `0dbba5eeb1cf17bda5a773d70a1a245a24192e29`, GitHub reports PR #6 `merged_at` as `2026-12-27T22:55:14Z`; the merge commit object's committer timestamp is `2026-12-27T22:55:13Z` (commit-object clock). The PR event timestamp is authoritative for the merge event.
- Register history and source-access dates that cannot be linked to retained command timestamps have been marked `date unverified`. Do not infer them from the date a revision row was later written.
- Current builder observation timestamp: `2026-12-27T23:04:03Z` (UTC). This timestamp applies only to the Round-8 correction observation, not to the older package/registry fetches.

The current research branch contains PR #6's merged audit files. This ADR remains Proposed and owner review is still required. No branch protection, CODEOWNERS, CI, package, application or merge policy was changed.
