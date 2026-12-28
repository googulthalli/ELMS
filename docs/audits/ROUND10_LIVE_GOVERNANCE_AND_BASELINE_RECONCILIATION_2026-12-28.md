# Round-10 — Live governance and implementation-baseline reconciliation

**Observation date:** 2026-12-28 (UTC; the GitHub connector does not expose a reliable per-call wall-clock timestamp).
**Repository:** `googulthalli/ELMS`
**Product:** KVR Studies — web application and Android application.
**Working branch:** `audit/round10-governance-and-baseline-reconciliation-2026-12-28`
**Base / audited branch:** `research/learnyst-competitor-product-features-2026-12-27`
**Base / audited HEAD:** `f37035f65bb99df96fcf5224f7084278cc1cdb03`
**Default branch:** `main` at `7bc6daeea484d91a2ad0d8eb0d171aac1a7f08af`
**Prior audit PR:** [PR #10](https://github.com/googulthalli/ELMS/pull/10), open/draft/unmerged at observation.
**Disposition:** Documentation-only reconciliation and implementation gate proposal. No application code, dependency manifests, workflows, branch rules, permissions, secrets, environments, infrastructure or deployment changes.

> This is a new source-tied snapshot. Historical reports remain unchanged. Branch/commit values below are observations at their named refs, not timeless state.

## 1. Executive disposition

ELMS is the owner-confirmed canonical engineering repository for KVR Studies web and Android. This decision was merged by the owner in [PR #9](https://github.com/googulthalli/ELMS/pull/9) at `2026-12-28T00:36:23Z`, merge commit `f37035f65bb99df96fcf5224f7084278cc1cdb03`. Repository purpose is settled. The remaining blocker is the technical implementation baseline inside ELMS.

The current source tree inspected at research HEAD contains **97 blobs, 46 subtree entries, 143 total tree entries, and zero submodule entries**. The earlier PR #10 review comment claiming 47 subtrees / 144 entries is not supported by the current raw recursive-tree response. The raw API response had `truncated=false`.

No runtime application project, app package manager manifest/lockfile, Android Gradle project/wrapper, Dockerfile, deployment entry point, API entry point or renderer entry point was identified in the tracked tree. The only matching `requirements-*.txt` files are inside the product IDEATION proposal directory and are draft inputs, not an approved runtime dependency manifest. This is a bounded tracked-tree finding, not proof that unlisted remotes, private artifacts, historical blobs, or externally hosted code do not exist.

**Shipment readiness remains NOT ESTABLISHED.** The next increment is S0 evidence completion and decision capture, not selecting a framework from a proposal or installing an arbitrary stack. The first implementation experiment should be a thin learner journey using synthetic content only after required stack/build decisions are approved.

## 2. Branch and PR provenance

| Role | Branch / PR | Full observed SHA | State / meaning |
|---|---|---|---|
| Default branch | `main` | `7bc6daeea484d91a2ad0d8eb0d171aac1a7f08af` | Protected by active repository ruleset; no changes made |
| Product/spec integration base | `research/learnyst-competitor-product-features-2026-12-27` | `f37035f65bb99df96fcf5224f7084278cc1cdb03` | Unprotected branch; source inventory audited |
| This working branch | `audit/round10-governance-and-baseline-reconciliation-2026-12-28` | Read latest PR/branch metadata | Isolated documentation proposal, created from research SHA above |
| Prior report branch | `audit/round9-live-baseline-and-shipment-plan-2026-12-28` | `90857b7724cf5059c288a63ab4f867dce47aca86` | PR #10 head; 8 commits ahead / 0 behind research; 2 audit files |
| Prior state-correction branch | `audit/round8-post-merge-state-correction-2026-12-28` | `7462b12f85a203d92c3c82d0be1244a51f279aae` | PR #8 open/draft/unmerged at last metadata read |
| Large specification proposal | PR #1 head is research | `f37035f65bb99df96fcf5224f7084278cc1cdb03` | Open/draft/unmerged; do not merge without owner decision |
| Owner-confirmed repo-purpose PR | PR #9 | `f9b93f0a3fad9cefd3e666b97632ab22b207d884` | Merged; merge commit `f37035f65bb99df96fcf5224f7084278cc1cdb03` |

**PR #10 comparison:** base `f37035f65bb99df96fcf5224f7084278cc1cdb03`; head branch `audit/round9-live-baseline-and-shipment-plan-2026-12-28`; 8 commits ahead, 0 behind; exactly two added files:
- `docs/audits/ROUND9_LIVE_BASELINE_AND_SHIPMENT_PLAN_2026-12-28.md`
- `docs/audits/ROUND9_SESSION_HANDOFF_2026-12-28.md`

Live PR metadata reports PR #10 OPEN / DRAFT / MERGEABLE, unmerged. The current compare, not a stale PR review note, is authoritative for its commit/file counts.

## 3. Repository governance — verified current state

The active repository ruleset endpoint was readable at `/repos/googulthalli/ELMS/rulesets/30651503`. Ruleset:
- Name `01`; target branch; enforcement `active`; condition `~DEFAULT_BRANCH`.
- Deletion blocked.
- Non-fast-forward updates blocked.
- Pull requests required, but `required_approving_review_count: 0`; no required reviewers; no code-owner review; no last-push approval; required review-thread resolution is enabled.
- Required status checks rule exists, but `required_status_checks: []` (empty).
- Bypass entries include deploy keys, repository roles and multiple integrations, with `bypass_mode: always`; API reports `current_user_can_bypass: always`.

Repository metadata confirms the connected identity has admin/maintain/push/pull/triage permissions. The `main` branch endpoint reports `protected: true`; its classic protection endpoint is not readable through this integration (403). Do not infer hidden classic-protection properties.

The research branch endpoint reports `protected: false` and classic protection disabled / required checks empty. The active ruleset condition targets only the default branch and does not cover research.

### Risk interpretation

- A pull-request rule with zero approvals requires the PR mechanism but does not establish independent human review.
- An empty required-check list is not a real named CI gate.
- Always-bypass principals can bypass matching rules; exact actor identities and business need should be reviewed by the repository owner.
- The research integration branch is currently writable without a protection rule according to its branch endpoint. This is a material source-control risk because it is the active spec/integration branch.
- No CI run was found for PR #10 head `90857b7724cf5059c288a63ab4f867dce47aca86`: workflow-runs query returned an empty list and combined commit statuses returned an empty list. This does not prove no workflow exists anywhere; the repository Actions workflow-list endpoint was not successfully enumerated.

### Owner-governed governance recommendation (proposal only)

1. Protect `research/learnyst-competitor-product-features-2026-12-27` against deletion and force-push; require PRs; require at least one approving review from a distinct eligible reviewer; dismiss stale approval on new commits; require resolution of review threads.
2. For `main`, require at least one approving review and a tested named status check after it exists; confirm how bypass actors are minimized and why any retained bypass is necessary. Keep an emergency path narrowly scoped and auditable.
3. Add CODEOWNERS only after actual reviewers/owners and coverage patterns are confirmed.
4. Introduce a documentation-only validation workflow first with read-only permissions. Run it on representative PRs; only then bind the exact resulting check name into branch rules.
5. Do not make an empty required-check rule stand in for a CI pipeline. Do not enable required checks until the workflow is reliable and visible.
6. Test the rule set on a non-production branch and preserve a documented recovery path before changing default-branch protections.

**No branch protection, ruleset, CODEOWNERS, Actions workflow, secret or permission was changed by this work.** An owner-operated settings change is proposed separately because the active policy includes bypass roles and default-branch controls.

## 4. Stale-document conflict and proposed reconciliation

`docs/audits/BUILDER_INSTRUCTIONS_FOR_CHATGPT.md` on research still contains Round-7/8 statements that:
- describe ELMS as only specifications/governance or say no separate application repo has been identified;
- instruct the builder to ask the owner to name another application repository or authorize creating one;
- say not to start application work until D-01 identifies a different repo;
- state D-01 / Issue #5 is the blocker for application repo identity.

Those instructions are superseded by owner-merged PR #9 and the current Issue #5 body. They must not be followed as live instructions. The old sections are historically accurate for their observation time and should be retained as history, not silently rewritten. A proposed current-state addendum should say:
- ELMS is canonical for KVR Studies web and Android.
- D-01 repository identity is resolved; Issue #5 remains OPEN only for S0 technical baseline.
- Application code may begin only after technical architecture/runtime/package/build choices and applicable review gates are resolved.
- Existing unrelated gates continue: T5 is NOT COMPLETE; T6 Phase B remains authorization-gated; PR #1 is still owner-controlled; no merges, infrastructure, CI/policy changes or deployment without applicable authorization.
- Every builder status report must state working branch, base branch, audited branch/HEAD, exact changed paths, and full SHAs.

This Round-10 proposal does not overwrite the historical Round-7/8 instructions. It proposes a new superseding checkpoint and an explicit cross-reference from older instructions.

## 5. Skill pack status — evidence and decision boundary

The repository tracks 32 skills and a dependency-free structural validator at `docs/agent-skills/scripts/validate_skills.py`. The validator locally enforces:
- required `name`, `description`, `license`, metadata version/profile/category/risk;
- `## When to Use`;
- one of exact `## Procedure`, `## Process`, or `## Workflow`;
- `## Outputs`;
- body length of at least 120 words;
- no symlinks under skill directories;
- optional trigger-eval JSON shape and positive/negative examples.

The recorded historical validator run failed: exit 1, 2 of 32 skills; identified skills are `observability-incident-response` and `provider-switching-handoff`. This Round-10 GitHub-only session did not execute Python or run the validator, so that failure is historical rather than freshly rerun.

The official Agent Skills format's required frontmatter is only `name` and `description`; ELMS's license/metadata/sections/word-count requirements are additional local quality policy. Do not present these local rules as violations of the official minimum. The correct next action is a SkillOps proposal to decide whether to keep strict local quality checks and repair the two affected skills, or relax the validator's additional conditions. Skill edits and validator-policy changes are a separate skill-pack change requiring owner approval under existing builder instructions. No such edits were made here.

## 6. S0 — minimum evidence to unblock first implementation

D-01 / Issue #5 should remain OPEN until all of the following are evidenced in a versioned baseline decision record:

1. **Repository inventory:** all relevant refs and commit identities, recursive tracked tree, submodules, Git LFS config/pointers, ignored/generated build artifacts where available, and confirmation of shallow/full clone status (the connector cannot run `git rev-parse --is-shallow-repository`; mark not verified).
2. **Web frontend:** selected framework/language/runtime/package manager; exact manifest and lockfile format; development/build/test commands; supported browser matrix; deployment target.
3. **API/backend:** language/runtime, package manager/lock; API entry point and contract versioning; auth/session model; database/storage boundaries; migration and backup/restore approach.
4. **Android:** native/cross-platform decision; language/build tool/JDK/SDK; Gradle wrapper if applicable; min/target SDK and tested device/API matrix; signing ownership.
5. **Shared contracts:** KVR content schema owner/versioning/validation; question/exam/attempt/result domain invariants; API error/idempotency contract; import and publication version boundaries.
6. **Rendering:** identify actual renderer source and ownership; distinguish app runtime from offline authoring/rendering tools; exact TeX/SVG/chart/map/font pipelines and licensing. T5 remains a separate hard gate for dependencies/assets.
7. **CI/CD:** reproducible setup, lint/type/test/build/schema/accessibility/security command map; workflow ownership and branch-target triggers. Do not invent commands before stack is selected.
8. **Operations:** hosting, environment separation, telemetry/alerting, SLOs, incident handling, backup/restore drills, rollback/forward-fix plan and release ownership.
9. **Decision trace:** every decision labeled APPROVED / PROPOSED / DEFERRED / NOT VERIFIED with source evidence, owner, date and affected surfaces. Proposal documents do not become approved by repetition.
10. **First vertical slice:** browse one synthetic sample practice package → start attempt → save answer → submit → display deterministic result. Define offline/poor network scope explicitly; no payment or production learner data in this first proof.

### Initial shipment sequence (risk-first)

| Increment | Exit outcome | Evidence required |
|---|---|---|
| S0 | Approved architecture/runtime ledger and exact inventory | Source tree inventory, explicit ADR decisions, command map, owners, risks |
| S1 | Reproducible thin application skeleton + health path | Fresh-checkout setup/build/type/lint/test and smoke checks tied to exact SHA |
| S2 | Identity and authorization foundation | Role matrix, tenant/data boundary if applicable, session tests, unauthorized-path tests |
| S3 | Content/question/exam core | Versioned schema, import validation, immutable published snapshots, scoring tests |
| S4 | Practice attempt journey | Start/resume/save/submit/score/review E2E with synthetic content and failure/retry coverage |
| S5 | Paid product/entitlement | Payment provider/legal/privacy approval; idempotent webhooks, refunds, expiry, access enforcement |
| S6 | Editorial publishing/rendering | T5 evidence closure and separately approved T6 Phase B where relevant; font, PDF, accessibility and renderer golden tests |
| S7 | Android parity | Supported device matrix, signed internal test build, network/offline, accessibility and API parity |
| S8 | Controlled launch | Privacy/security/accessibility signoff, support readiness, SLO/alerts, restore/rollback evidence, human release approval |

The first value proof is S4 built from S0-S3, not a feature-complete LMS. Payments and advanced analytics are explicitly outside the initial synthetic practice-journey experiment unless the owner reprioritizes.

## 7. Work authorization and preserved gates

The user's written instruction authorizes safe repository work and recommendations; this PR remains a proposal and is not production authorization. Existing ELMS guardrails continue to apply:
- No commits to `main`.
- No merge/close/ready-for-review transition for PR #1, PR #8, PR #10 or this PR without the owner's separate integration decision.
- No force-push, deletion or rewrite of existing branches.
- No changing CI, rulesets, branch protection, CODEOWNERS, secrets or environments without a separate scoped owner approval.
- No dependency installation, package download/unpack, renderer execution or T6 Phase B without the specific gate authorization.
- No cloud provisioning, signing key operations, production data, payment provider activation or production deployment.
- No runtime/framework/dependency selection merely because a candidate appears in IDEATION.

## 8. Evidence ledger and limitations

| Area | Result | Evidence / limitation |
|---|---|---|
| Repository identity | VERIFIED | PR #9 merged; Issue #5 owner decision |
| Main branch | VERIFIED | Branch ref `main` SHA `7bc6daeea484d91a2ad0d8eb0d171aac1a7f08af`; repository ruleset endpoint |
| Research branch | VERIFIED | HEAD `f37035f65bb99df96fcf5224f7084278cc1cdb03`; branch API reports unprotected |
| Recursive source tree | VERIFIED | Raw recursive tree, `truncated=false`, 97 blobs + 46 subtree entries = 143 total; zero submodules |
| PR #10 | VERIFIED | Open/draft/unmerged/mergeable; head `90857b7724cf5059c288a63ab4f867dce47aca86`; 8 commits; 2 changed files; base `f37035f65bb99df96fcf5224f7084278cc1cdb03` |
| Main ruleset | VERIFIED | Active ruleset id `30651503`; 0 approvals; empty required checks; always-bypass entries |
| Classic main branch protection detail | NOT VERIFIED | API read blocked with 403 for this integration |
| Research branch protection | VERIFIED ABSENT | Branch endpoint reports `protected=false`, classic protection disabled |
| PR #10 workflow runs | NONE RETURNED | Exact head queried; workflow-runs list empty |
| PR #10 commit statuses | NONE RETURNED | Combined commit statuses empty |
| Actions workflow inventory | NOT VERIFIED | Workflow-list endpoint was not successfully enumerated |
| Runtime/build/tests/security/accessibility | NOT RUN | No app stack exists in observed tree; not a passing result |
| Validator | HISTORICAL FAIL | Exit 1 / 2 of 32 in prior recorded run; not rerun in this session |
| Shallow clone status | NOT VERIFIED | No local clone/terminal access through GitHub connector |

## 9. Owner decisions proposed (not applied)

1. Confirm whether the owner wants a separate governance PR to configure protection for research and tighten main review/check rules (recommended). No settings changed.
2. Decide the SkillOps policy option: preserve current strict structural rules and repair the two skill files, or amend validator rules to separate official-format validity from ELMS quality policy. No skill files changed.
3. Confirm S0 evidence scope and owners for web, API, Android, schema, renderer and operations decisions. Candidate technology comparison will follow source inventory; no selection is implied.
4. Keep Issue #5 open until S0 has a source-backed decision ledger and reproducible command map.
5. Keep T5 NOT COMPLETE and T6 Phase B separately gated.

## 10. Report discipline for future repository work

Every future status report must include:
- repository;
- working branch and full HEAD SHA;
- base branch and full SHA;
- audited branch and full SHA;
- default branch and full SHA;
- changed paths;
- commits/PRs/issues/comments made, with URLs/IDs;
- exact commands/actions and results;
- verified, failed, not run, and not verified states separated;
- T5, T6, D-01 gate status;
- all owner decisions still required.

Never report only "I worked on ELMS." State exactly where the work occurred to prevent branch confusion. A branch name alone is insufficient; report its full SHA.
