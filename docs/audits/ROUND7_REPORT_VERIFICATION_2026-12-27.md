# Round-7 execution report — independent repository verification

**Repository:** `googulthalli/ELMS`
**Working branch (this audit):** `arena/8a269268-elms`
**Audited branch:** `research/learnyst-competitor-product-features-2026-12-27` (PR #1, OPEN, DRAFT, not merged)
**Base branch:** `main`
**Audited research HEAD:** `39daede249e1faa77e6c00b0f148622db81b1098` (parent `3cf9f32124b69654edb5e49d3ee248223e690ddf`)
**Base HEAD (`origin/main`):** `7bc6daeea484d91a2ad0d8eb0d171aac1a7f08af`
**Observation time:** 2026-12-27T22:52Z (UTC). Commands and results are listed in §7.
**Changed by this audit:** documentation only (`docs/audits/`, one snapshot row in ADR-0001). No write to `main`, the research branch, CI, dependencies, or application code.

---

## 1. Verdict

The round-7 report is **substantially accurate on repository state**. Every git, PR, and issue fact I checked matches the live repository. The external dependency evidence also holds up when re-checked from the allowed hosts.

The report has **four problems that matter**:

1. **Future-dated evidence.** The register (Rev 1.5), the ADR, and the report all date observations `2026-12-28`. Today is `2026-12-27` (UTC). Evidence cannot be observed tomorrow. This must be corrected or explained before the register is treated as provenance.
2. **"0 workflow runs / 0 status checks" is presented as neutral evidence.** The repository has **no CI at all**. There is no `.github/` directory, and the Actions API reports 0 workflows. Zero checks means *no automated gate exists*, not that checks were run and passed.
3. **Governance gates are procedural, not enforced.** The `main` ruleset requires a PR but has **0 required approvals, an empty required-status-check list, no CODEOWNERS, and a long bypass list**. The research branch has **no protection rule at all**. The "owner-review boundary" in ADR-0001 is therefore a convention, not a control.
4. **Two of 32 skills fail the repository's own structural validator** (`validate_skills.py` exits 1). The README describes the pack as a complete installation.

The report's recommendation (keep PR #1 OPEN and DRAFT; resolve D-01 / Issue #5 first) is **correct and I endorse it**. Nothing in this audit changes T5's status: T5 remains NOT COMPLETE.

---

## 2. Claim-by-claim verification

Legend: **V** = verified by builder in this session · **C** = verified with a correction · **X** = contradicted · **N** = not re-verified in this session.

| # | Report claim | Result | Builder evidence |
|---|---|---|---|
| 1 | Base `main` HEAD `7bc6dae…`; research tip `39daede…`; previous HEAD `3cf9f32…` | **V** | `git rev-parse origin/main`; `3cf9f32` is an ancestor of `39daede` |
| 2 | Branch is 72 ahead / 0 behind `main` | **V** | `git rev-list --left-right --count origin/main...HEAD` → `0 72` |
| 3 | Commit `39daede` changes exactly one file (the register) | **V** | `git diff --name-status 3cf9f32 39daede` → one `M` line |
| 4 | Register is Rev 1.5; history row added; stale header fixed | **V** | Diff reviewed; header now reads Rev 1.5 |
| 5 | Register blob `7871684558323b6a5e9970b73a44aebb611c2010` | **V** | `git rev-parse HEAD:<register path>` matches |
| 6 | KaTeX 0.19.4 npm `dist.integrity` `sha512-A6BFAST8…` | **V** (upgraded from "auditor-supplied") | Re-fetched `registry.npmjs.org/katex/0.19.4` in this session; value matches |
| 7 | Commander 15.0.0 integrity `sha512-z67u4Zh…` and `engines >=22.12.0`, ESM | **V** (upgraded) | npm registry: integrity matches; `engines.node` `>=22.12.0`; `type` `module`. The same integrity appears in KaTeX v0.19.4 `pnpm-lock.yaml` (fetched via GitHub API) |
| 8 | KaTeX tag v0.19.4 exists; release assets `katex.tar.gz` / `katex.zip` | **V** | `gh api repos/KaTeX/KaTeX/releases/tags/v0.19.4` → published `2026-12-27T07:49:44Z` |
| 9 | NumPy 2.5.0 requires Python ≥3.12; NumPy 2.4.0 supports Python 3.11 | **V** (upgraded) | PyPI JSON: `2.5.0` → `>=3.12`; `2.4.0` → `>=3.11`. The NumPy news page itself was not fetched; the PyPI metadata is consistent with the register |
| 10 | Valkey is BSD-3-Clause; COPYING checked on `unstable` | **V** | `valkey-io/valkey` `COPYING` at `unstable` → BSD 3-Clause |
| 11 | Valkey exact-release licence check still pending | **C** — now partly closed | `COPYING` at tag `9.2.2` (the newest non-prerelease release observed on 2026-12-27) → BSD 3-Clause. Any release the project actually adopts must still be checked at its own tag |
| 12 | Issue #3 comment `8132417857` posted once, by the builder account | **V** | Comment exists; author `googulthalli`; created `2026-12-27T22:47:56Z`; Issue #3 has 6 comments |
| 13 | Issue #4 OPEN, 5 comments; Issue #5 OPEN, 1 comment | **V** | `gh issue view` |
| 14 | PR #1 OPEN, DRAFT, not merged, 72 commits, 23 changed files, mergeable | **V** | `gh pr view 1`: `state OPEN`, `isDraft true`, `mergeable MERGEABLE`, 72 commits, 23 files, +4610/−2 |
| 15 | "Push workflow runs on new HEAD: 0; PR workflow runs: 0; combined status checks: 0" | **C** — misleading as stated | The repository has **no `.github/` directory**; the Actions API returns `total_count: 0`. This is the absence of CI, not a passing or failing check. See §3.1 |
| 16 | `main` is protected; no writes to `main`; PR #1 not merged | **V** with qualification | Ruleset `01` (id 30651503) is active on the default branch and requires PRs. It has 0 required approvals and no required status checks. See §3.2 |
| 17 | Application source is not in the repo; D-01 / Issue #5 blocks runtime work | **V** | 93 tracked files. No `package.json`, `pyproject.toml`, `Dockerfile`, lockfile, Android project, or backend. The only manifests are `requirements-p0.txt` and `requirements-dev.txt`, both inside `IDEATION/`. Issue #5's body reports the same finding |
| 18 | Register dates (`28 December 2026`, "auditor fetched 2026-12-28") | **X** | Today is 2026-12-27 UTC. Dates later than the observation time cannot be right. See §3.3 |
| 19 | "Auditor could not reach registries; builder session was blocked" | **C** | The allowed hosts include `registry.npmjs.org`, `pypi.org`, and `github.com`, and this session reached all three from the shell. The earlier rejection was a limit of one fetch tool, not of the environment. Do not generalise it |
| 20 | KaTeX has 60 bundled font files with unresolved licences | **N** | Not re-counted this session. The licence-gap conclusion is consistent with the register and is not contradicted |
| 21 | Matplotlib 3.11.2 / nine direct dependencies / platform wheels unresolved | **N** | Not re-verified. Remains blocked on D-01 (target runtime) |
| 22 | Node LTS/EOL posture (Node 26 Active LTS; Node 20 EOL) | **N** | Not re-verified |

---

## 3. Findings the report does not state

### 3.1 No CI exists (severity: high)

- No `.github/` directory, no workflow files, and no CODEOWNERS file in the tree.
- Actions API: `total_count: 0`.
- Consequence: **nothing automatically checks any documentation change**. The register's links, JSON fixtures, and the skills validator are not run by anything.
- The report's "0 checks" line should read: *"no automated checks are configured."*

### 3.2 Governance is procedural, not enforced (severity: high)

Ruleset `01` (id `30651503`, target: default branch `main`, enforcement `active`):

- Rules: `deletion`, `non_fast_forward`, `pull_request`, `required_status_checks`.
- `pull_request`: `required_approving_review_count: 0`, `require_code_owner_review: false`, `required_reviewers: []`, `required_review_thread_resolution: true`.
- `required_status_checks`: an **empty list**. The rule has no effect, because no check names are required.
- Bypass actors include deploy key, repository roles 2/4/5, and seven integrations. Their `bypass_mode` is `always`.
- **The research branch has no protection** (`protected: false`). The ADR's "do not rewrite/force-push" rule relies on people following it.
- Branch protection detail (`/branches/main/protection`) returns 403 to this token, so the rule set above is the only authoritative view available.

Consequence: the "owner review" the ADR and report describe is **not enforced by the platform** for either branch.

### 3.3 Future-dated evidence (severity: high — provenance)

Dates later than today appear in:

- Register Rev 1.5 "Date: 28 December 2026" and revision-history rows dated `2026-12-28`.
- Register §12 "auditor-fetched 2026-12-28" (for KaTeX, Commander, NumPy, and Valkey evidence).
- ADR-0001 date `2026-12-28`, and snapshot rows timestamped `2026-12-28T00:00:00Z`.

The true observation time of the auditor's fetches is unknown. Either the auditor's clock or timezone was wrong, or the rows were written with a guessed date. **Until corrected, no `2026-12-28` value should be cited as evidence.** The values themselves were re-checked today and match, so the correction is to the *dates*, not the content.

### 3.4 Skills pack structural failures (severity: medium)

`python3 docs/agent-skills/scripts/validate_skills.py` → `Skills checked: 32; issues: 2`, exit code **1**:

- `observability-incident-response`: `missing procedure/process/workflow`. Its procedure headings are "Observability Procedure" and "Incident Procedure"; the validator looks for the exact heading `## procedure`.
- `provider-switching-handoff`: same error. Its headings are "Before Switching" and "Provider-Switch Rules".

Either the skill contract (heading names) or the validator rule needs a decision. Editing skill files is a skill-pack change under SkillOps, so it needs owner approval and a version note. It is **not** done in this audit.

### 3.5 Sandbox / clone hygiene (severity: low, process)

The audit clone was initially **shallow** (`git rev-parse --is-shallow-repository` → `true`), so the first `git log` showed a parentless `39daede`. This was fixed with `git fetch --unshallow origin`. Any future audit should check shallowness before reading history, and should state the result.

---

## 4. Risks

| Risk | Likelihood | Impact | Current control | Gap |
|---|---|---|---|---|
| Future-dated evidence is trusted | Medium | High (wrong provenance) | None | Fix dates (§5, P0) |
| Undetected doc breakage (dead links, bad JSON, validator regressions) | High | Medium | Manual only | No CI (§3.1) |
| Research branch rewritten or deleted | Low | High | Convention only | No protection rule (§3.2) |
| `main` changed by an admin/integration bypass | Low | High | Ruleset with broad bypass | Bypass list is wide (§3.2) |
| Dependency chosen from "latest" metadata without a resolver | Medium | High | Register warnings | Needs D-01 runtime (§5) |
| Font licence assumed from MIT code licence | Medium | High | Register blocks it | Per-font review still open |
| Skills pack declared "complete" while failing validation | Medium | Low–medium | Validator exists | Two failing skills (§3.4) |

---

## 5. Recommendations (priority order)

| Pri | Action | Owner | Gate |
|---|---|---|---|
| P0 | Correct the `2026-12-28` dates in the register and ADR to the true UTC observation times, or annotate them as unverifiable | Builder (ChatGPT) via PR to research | None — documentation |
| P0 | Keep PR #1 OPEN and DRAFT; do not merge | Owner decides | Owner integration decision |
| P0 | Resolve D-01 / Issue #5 (canonical application repo or explicit authorisation to create one) | Owner | Owner |
| P1 | Replace "auditor-supplied" wording for KaTeX, Commander, NumPy, and Valkey with the builder re-verification in §2 (date, command, result) | Builder via PR to research | None |
| P1 | Decide the CI position: either authorise a documentation-only check (link check, JSON parse, skills validator) on PRs to the research branch, or accept "no CI" in writing | Owner | Owner authorisation (CI change) |
| P1 | Protect the research branch (no deletion, no force-push; PR required) and add `CODEOWNERS` for `IDEATION/` and `docs/adr/` | Owner | Owner authorisation (branch rules) |
| P1 | Decide the two skill-validator failures: rename headings to `## Procedure`, or amend the validator rule; bump the skill-pack version either way | Owner | Owner (SkillOps change) |
| P2 | Re-count KaTeX fonts and re-check Matplotlib exact resolution after D-01 | Builder | After D-01 |
| P2 | Pick a Valkey release tag only when a decision needs it; check COPYING at that tag | Builder | Decision-driven |

---

## 6. What this audit did and did not do

**Did (read-only, or documentation in this branch):**
- Read git history, refs, and diffs.
- Read PR #1, Issues #3–#5, the repository ruleset, and the Actions workflow count.
- Fetched npm, PyPI, and GitHub API metadata. No tarball was downloaded, no package was installed, and no lifecycle script was run.
- Ran the repository's own skills validator (read-only) and a JSON parse of the P0 fixtures (read-only).
- Wrote this file and the builder instructions, and added one snapshot row to ADR-0001.
- Posted one verification comment on Issue #3 (see §8).

**Did not:**
- Write to `main`, merge or close any PR, delete or rewrite any branch.
- Install packages, run renderers, tests, or builds, or change CI.
- Provision cloud resources or create an application repository.
- Fix the skills validator failures or edit the register (those are owner-gated or belong to the research branch's PR flow).

---

## 7. Commands used (reproducible)

```bash
git rev-parse --is-shallow-repository            # → false after: git fetch --unshallow origin
git rev-parse origin/main                         # 7bc6dae…
git merge-base --is-ancestor 3cf9f32 39daede      # ancestor ok
git rev-list --left-right --count origin/main...HEAD   # 0 72
git diff --name-status 3cf9f32 39daede            # one M: register
git rev-parse HEAD:"IDEATION/AGENTS PROPOSED PRODUCT OVERALL FEATURES/KVR_RENDERER_DEPENDENCY_AND_MAP_DATA_LICENCE_REGISTER_v1.0.md"
gh pr view 1 --json state,isDraft,mergeable,commits,changedFiles
gh issue view 3 --json comments                   # 6 comments
gh api repos/googulthalli/ELMS/issues/comments/8132417857
gh api repos/googulthalli/ELMS/actions/workflows --jq .total_count    # 0
gh api repos/googulthalli/ELMS/rulesets/30651503
curl -s https://registry.npmjs.org/katex/0.19.4
curl -s https://registry.npmjs.org/commander/15.0.0
curl -s https://pypi.org/pypi/numpy/2.5.0/json
gh api "repos/KaTeX/KaTeX/contents/pnpm-lock.yaml?ref=v0.19.4"   # base64 → grep commander@15.0.0
gh api repos/KaTeX/KaTeX/releases/tags/v0.19.4
gh api "repos/valkey-io/valkey/contents/COPYING?ref=unstable"    # and ?ref=9.2.2
python3 docs/agent-skills/scripts/validate_skills.py              # exit 1, 2 issues
python3 -c "import json; json.load(open(...))"    # 7 P0 fixture JSON files: all parse
```

---

## 8. GitHub actions taken

- Committed this audit to `arena/8a269268-elms` and pushed to that branch only.
- Posted one verification comment on Issue #3 (T5) summarising §1 and the open items.
- Opened a **draft** PR from `arena/8a269268-elms` into the research branch, for owner review. It is not to be merged by the agent.
- Did not touch PR #1, PR #2, Issue #4, Issue #5, or `main`.

---

*Status: T5 remains NOT COMPLETE. This document is evidence and recommendation, not an approval of any dependency, font, service, or runtime.*

## Round-8 follow-up — date provenance scope correction (PR #7)

**Repository:** `googulthalli/ELMS`  
**Round-7 audit working branch:** `arena/8a269268-elms`  
**Round-7 audited branch:** `research/learnyst-competitor-product-features-2026-12-27`  
**PR #7 working branch:** `arena/round8-date-provenance-2026-12-27`  
**PR #7 base branch:** `research/learnyst-competitor-product-features-2026-12-27`  
**PR #7 base SHA:** `0dbba5eeb1cf17bda5a773d70a1a245a24192e29`  
**PR #7 historical head at the previous verification checkpoint:** `67af3c3456b9fbdbd1497cd1b589287c08317aef` (27 commits ahead / 0 behind base at that checkpoint; this is not the current PR head).

The original Round-7 report's finding that unsupported `2026-12-28` dates were not limited to the T5 register and ADR is correct. A follow-up scan of the PR #7 tree found unsupported date assertions in the other product/specification documents, `requirements-p0.txt`, the fixture README/manifest, and six fixture JSON `createdDate` fields.

The following additional files are corrected on PR #7's working branch: competitor feature/source register; educational content/visual markup contract; external LLM authoring prompt module; math equation content contract; proposed stack/toolchain requirements; requirements traceability draft; product owner direction/MVP0 scope; zero-budget rendering/hosting strategy; product overall features research proposal; `requirements-p0.txt`; and fixture-p0 README, manifest, and six subject fixtures.

For historical document revision/header dates and source-access dates, the exact original observation timestamps could not be reconstructed; those claims are marked `date unverified`. The requirements comment no longer claims current candidates were observed “as of 2026-12-28”. The fixture metadata `authoredDate` / `createdDate` values now say `date unverified`; synthetic fixture dates inside the History sample (years 1000, 1020–1025 and 1040) are fictional sample data and remain unchanged. No fixture renderer, test, or schema validator was run; no JSON shape beyond the date string value was modified.

**Timestamp reconciliation:** GitHub's PR #6 `merged_at` is `2026-12-27T22:55:14Z`. The merge commit object's committer timestamp is `2026-12-27T22:55:13Z`; the one-second difference is retained as separate event/commit metadata, and the ADR uses the PR event time for the merge event.

The Round-7 audit's own recorded observation date/time `2026-12-27T22:52:35Z` and its working branch remain historical facts; PR #7 uses a separate working branch. No changes were made to `main`, PR #1, CI/workflows, branch rules, CODEOWNERS, skills, app code, packages or cloud infrastructure. T5 remains NOT COMPLETE and PR #7 remains draft pending owner review.


## Round-8 final review follow-up — 2026-12-28T00:00:00Z (UTC)

**Repository:** `googulthalli/ELMS`  
**Working branch:** `arena/round8-date-provenance-2026-12-27`  
**Base branch:** `research/learnyst-competitor-product-features-2026-12-27`  
**Base SHA:** `0dbba5eeb1cf17bda5a773d70a1a245a24192e29`  
**Inspected PR head / parent for this documentation update:** `0f9888029d571d6ff8dacdbdf246bfe41ad57a8f`  
**Changed by this follow-up:** this report only.

The prior `67af3c3456b9fbdbd1497cd1b589287c08317aef` value above is explicitly historical. At this follow-up inspection, GitHub reports PR #7 at `0f9888029d571d6ff8dacdbdf246bfe41ad57a8f`, OPEN / DRAFT / UNMERGED, 28 commits, 21 changed files, +116 / -78, with the base branch unchanged at `0dbba5eeb1cf17bda5a773d70a1a245a24192e29`. The PR body and changed-file list were read from live PR metadata. The audit report does not attempt to embed the SHA of the commit that will result from this update; the inspected head above is the parent snapshot.

A second reviewer reported a scan of all tracked files at PR head `0f9888029d571d6ff8dacdbdf246bfe41ad57a8f`: remaining `2026-12-28` strings were classified as correction notes, descriptions of the original date problem, or the ADR's correction statement, not as unsupported observation-date assertions. This report records that as **reviewer-reported, not independently re-run by this session**. The earlier builder limitation about an incomplete 59-file scan remains historically accurate for that earlier session and is not silently rewritten as though that scan had been completed then.

The PR #6 merge metadata remains distinct: GitHub `merged_at` is `2026-12-27T22:55:14Z`; merge commit object committer timestamp is `2026-12-27T22:55:13Z`. The two values describe different events and are not a one-second inconsistency to normalize.

No other branch was written. `main` and PR #1 remain outside this change. PR #7 remains a draft proposal for owner review; this follow-up does not approve or merge it. T5 remains NOT COMPLETE; D-01 / Issue #5 remains the application-source/runtime blocker; T6 Phase B remains authorization-gated.


## Round-8 post-merge state correction — 2026-12-28 (UTC)

**Repository:** `googulthalli/ELMS`  
**Working branch:** `audit/round8-post-merge-state-correction-2026-12-28`  
**Base branch:** `research/learnyst-competitor-product-features-2026-12-27`  
**Base / audited HEAD at branch creation:** `e61a911fc5d2315ec1b666043341b72eaad8ae9f`  
**Parent snapshot:** `e61a911fc5d2315ec1b666043341b72eaad8ae9f`  
**Changed in this correction:** audit report and builder instructions only.

### Verified repository transition

The live GitHub PR metadata and branch refs supersede the earlier Round-8 statement that PR #7 remained OPEN / DRAFT / UNMERGED.

- PR #7 is **MERGED**. GitHub reports `merged_at = 2026-12-27T23:59:08Z`, `closed_at = 2026-12-27T23:59:09Z`, and merger `googulthalli`.
- PR #7 head: `95e253287ef9650b573903f40a047ba00e60fa86`.
- Merge commit: `e61a911fc5d2315ec1b666043341b72eaad8ae9f`.
- Merge commit has two parents: PR #7 base `0dbba5eeb1cf17bda5a773d70a1a245a24192e29` and PR #7 head `95e253287ef9650b573903f40a047ba00e60fa86`. GitHub reports both signature verification as valid and the merge event at `2026-12-27T23:59:08Z`.
- The live `research/learnyst-competitor-product-features-2026-12-27` branch points to `e61a911fc5d2315ec1b666043341b72eaad8ae9f`; comparing that commit with the branch returned identical (0 ahead / 0 behind).
- The live `main` branch remains at `7bc6daeea484d91a2ad0d8eb0d171aac1a7f08af`.
- PR #1 remains OPEN / DRAFT / UNMERGED, with research as its head and main as its base. At this verification PR #1 reports 105 commits and 25 changed files. Its current mergeability metadata is not evidence of approval or CI.

### Corrections to historical wording

The previous paragraph ending “PR #7 remains a draft proposal for owner review” and the earlier live-state row in the builder instructions were accurate only before the merge event. They are superseded by this addendum. Earlier review snapshots, commit counts and branch identities remain historical records and must not be rewritten as if they were observed after merge.

Issue #3 comment `8133803362` already records the merge event and the reviewer’s clock note; this update does not create a duplicate correction comment.

### Outstanding delivery gates

- **D-01 / Issue #5:** OPEN; the canonical application repository and runtime remain unidentified in ELMS. Do not create app/runtime files or a new app repository until the owner resolves the issue.
- **T6 Phase B:** not authorized. Do not run schema validation, renderers, fixtures or smoke tests. The required exact authorization phrase remains `AUTHORIZE T6 STATIC JSON-SCHEMA VALIDATION`.
- **T5:** NOT COMPLETE. Dependency and renderer evidence is not dependency approval and no runtime-specific resolution can be closed without D-01.
- **Skills validator:** the previous Round-7 audit reported 2 of 32 skills failing. This correction did not run the validator; current pass/fail state is not re-verified.
- **CI:** previous audit found no workflows. This correction did not introduce or execute CI.
- **Research branch protection / CODEOWNERS / approval policy:** unchanged by this correction. Research branch protection was reported absent; main's ruleset was reported as requiring PRs but 0 approving reviews and no required check names. No governance setting was changed.

No code, dependency, fixture, CI, policy, skill, application, or cloud changes are included. No write was made to `main`, PR #1, or the merged PR #7 branch.

### Verification provenance and limits

**Verified by live GitHub connector reads:** PR #7 metadata; PR #1 metadata; research and main branch refs; PR #7 merge commit metadata and parent list; comparison of research branch with merge commit; existing Issue #3 comment history; ruleset 30651503; six required repository skill files read from the research tree before preparing this correction.

**Not verified in this correction:** local shallow-clone status, skill validator execution, JSON schema validation, renderer/build/test status, Actions workflow count via a fresh successful listing, current protection rules beyond the ruleset read, and a new full-tree scan for date strings. No claim of these checks passing is made.
