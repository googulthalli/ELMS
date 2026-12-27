# ADR-0001 — Preserve the research branch and owner-review boundary

**Status:** Proposed — owner review required  
**Date:** 2026-12-28 · Snapshot updated after live re-audit  
**Decision owner:** KVR Studies product owner  
**Repository:** googulthalli/ELMS

## Context

ELMS has two relevant refs with different content:

- main is at 7bc6daeea484d91a2ad0d8eb0d171aac1a7f08af.
- research/learnyst-competitor-product-features-2026-12-27 is at 24ce7980389c80b691216cde2c1f2c2b57ac885b (live PR #1 head on the current audit).

A live compare on 2026-12-28 reports the research branch **66 commits ahead and 0 behind** main. The merge base is the main tip. The main tree still contains a zero-byte IDEATION/AGENTS PROPSED PRODUCT OVERALL FEATURES/TEMP file and the misspelled directory. The research branch removes the stale TEMP paths and contains the corrected KVR product/contract corpus, T5 register, six P0 fixtures, manifest and README. The live compare enumerates 23 changed paths in the PR; the compare API reports 22 changed-file entries because rename/path handling differs from the PR changed-file view.

PR #1 was read-only inspected on 2026-12-28: OPEN, DRAFT, UNMERGED; base main; head the research branch at 24ce7980; detailed PR data reports mergeable=true. The live PR currently contains 66 commits and 23 changed files. No PR state or branch ref was modified by this ADR work.

The prior round-4 note reported GitHub App 403 errors. Those are not reproducible in this session: repository, issue and PR reads work, and comments were successfully posted to the existing issues. The earlier 403 disposition is stale for this session.

The full 26-domain requirements synthesis is available as a local owner-review draft (708 lines) and is intentionally not yet committed. The committed traceability matrix is the review entry point; the full synthesis must be reviewed before any decision to commit or consolidate it as a canonical product baseline.

## Decision (proposed)

1. Keep the research branch as the only write target for this documentation work.
2. Do not commit to, cherry-pick into, rebase, force-push or otherwise rewrite main.
3. Keep PR #1 OPEN / DRAFT / UNMERGED until the owner makes the explicit integration decision and required review/acceptance gates are satisfied.
4. Commit supporting governance and traceability artefacts on the research branch, clearly labelled DRAFT / PROPOSED / NOT APPROVED where appropriate.
5. Keep the full requirements synthesis uncommitted until the owner reviews it; do not create a competing canonical feature specification.
6. Keep issue #3 (T5), #4 (T6) and #5 (application repository/runtime) as the existing control points; do not create duplicate issues.
7. Do not install packages, run renderers/tests/builds, modify CI, provision cloud resources or implement application code without the relevant written owner authorization.

## Alternatives considered

| Alternative | Disposition | Reason |
|---|---|---|
| Directly repair main | Rejected | Would fork the existing branch/PR history and bypass owner-controlled integration. |
| Merge PR #1 now | Not an agent decision | Integration is owner-controlled; PR remains draft despite current mergeable metadata. |
| Rebase or force-push the research branch | Rejected | No need; compare reports 0 commits behind and preserves the reviewed ancestry. |
| Commit the full synthesis immediately | Deferred | Owner has not yet reviewed it; the traceability matrix is the review entry point. |
| Commit WP-F / full feature finalization and treat WP-S / WP-R as approved implementation contracts | Deferred or draft-only | The v3 completion proposal was held at the owner-review gate: without approval of the consolidated requirements baseline and identification of the canonical application repository, feature finalization cannot become normative and stack/requirements files must remain clearly marked proposals. The v4 instructions permit the supporting traceability/stack/requirements artefacts to be committed only in draft status; they do not authorize implementation or dependency adoption. |
| Create a new application repository | Not authorized | Issue #5 requires the owner to identify the canonical repo or explicitly authorize creation. |

## Consequences

- The product/contract corpus remains reviewable and isolated from protected main.
- Main continues to show the pre-fix TEMP/directory state until the owner decides how to integrate PR #1.
- PR metadata and branch ancestry must be refreshed immediately before any later merge decision.
- The stack and requirements artefacts remain proposals; they are not dependency manifests for an actual app.
- Platform-specific implementation remains blocked by issue #5.
- The owner can review the 26-domain traceability matrix before accepting the complete synthesis.

## Evidence and references

- Main → research branch compare (live re-audit 2026-12-28): 66 ahead / 0 behind; merge base 7bc6daee; research head 24ce7980389c80b691216cde2c1f2c2b57ac885b.
- Branch tip verification: live PR #1 reports head 24ce7980389c80b691216cde2c1f2c2b57ac885b; main → research compare reports 66 ahead / 0 behind.
- No push-triggered workflow runs or commit status checks were returned for this head in the current read; this is NOT evidence that CI passes or that no other checks exist.
- Main TEMP file: IDEATION/AGENTS PROPSED PRODUCT OVERALL FEATURES/TEMP (zero-byte file).
- PR #1: https://github.com/googulthalli/ELMS/pull/1
- Issues: https://github.com/googulthalli/ELMS/issues/3 · https://github.com/googulthalli/ELMS/issues/4 · https://github.com/googulthalli/ELMS/issues/5
- Repository governance skills: .agents/skills/documentation-adr-maintenance/SKILL.md and .agents/skills/source-control-governance/SKILL.md.

## Review triggers

Revisit this ADR when the owner approves PR #1 integration, identifies the application source repository, changes the MVP scope, or authorizes application implementation / Phase B execution.
