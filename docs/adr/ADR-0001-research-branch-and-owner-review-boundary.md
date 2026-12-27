# ADR-0001 — Preserve the research branch and owner-review boundary

**Status:** Proposed — owner review required  
**Date:** 2026-12-28  
**Decision owner:** KVR Studies product owner  
**Repository:** googulthalli/ELMS

## Context

ELMS has two relevant refs with different content:

- main is at 7bc6daeea484d91a2ad0d8eb0d171aac1a7f08af.
- research/learnyst-competitor-product-features-2026-12-27 is at ada4bc2fffe3de7c71e3f242ceda2e7fe725c183.

A live compare reports the research branch **59 commits ahead and 0 behind** main. The merge base is the main tip. The main tree still contains a zero-byte IDEATION/AGENTS PROPSED PRODUCT OVERALL FEATURES/TEMP file and the misspelled directory. The research branch removes the stale TEMP paths and contains the corrected KVR product/contract corpus, T5 register, six P0 fixtures, manifest and README.

PR #1 was read-only inspected on 2026-12-28: OPEN, DRAFT, UNMERGED; base main; head the research branch at ada4bc2f; detailed PR data reports mergeable=true. It has 59 commits and 18 changed files. No PR state or branch ref was modified by this ADR work.

The prior round-4 note reported GitHub App 403 errors. Those are not reproducible in this session: repository, issue and PR reads work, and comments were successfully posted to the existing issues. The earlier 403 disposition is stale for this session.

The full 26-domain requirements synthesis is available as a local owner-review draft (708 lines) and is intentionally not yet committed. It must be reviewed and consolidated before it becomes a canonical product specification.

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
| Create a new application repository | Not authorized | Issue #5 requires the owner to identify the canonical repo or explicitly authorize creation. |

## Consequences

- The product/contract corpus remains reviewable and isolated from protected main.
- Main continues to show the pre-fix TEMP/directory state until the owner decides how to integrate PR #1.
- PR metadata and branch ancestry must be refreshed immediately before any later merge decision.
- The stack and requirements artefacts remain proposals; they are not dependency manifests for an actual app.
- Platform-specific implementation remains blocked by issue #5.
- The owner can review the 26-domain traceability matrix before accepting the complete synthesis.

## Evidence and references

- Main → research branch compare: 59 ahead / 0 behind; merge base 7bc6daee.
- Branch tip verification: compare ada4bc2fffe3de7c71e3f242ceda2e7fe725c183 to the named branch: identical.
- Main TEMP file: IDEATION/AGENTS PROPSED PRODUCT OVERALL FEATURES/TEMP (zero-byte file).
- PR #1: https://github.com/googulthalli/ELMS/pull/1
- Issues: https://github.com/googulthalli/ELMS/issues/3 · https://github.com/googulthalli/ELMS/issues/4 · https://github.com/googulthalli/ELMS/issues/5
- Repository governance skills: .agents/skills/documentation-adr-maintenance/SKILL.md and .agents/skills/source-control-governance/SKILL.md.

## Review triggers

Revisit this ADR when the owner approves PR #1 integration, identifies the application source repository, changes the MVP scope, or authorizes application implementation / Phase B execution.
