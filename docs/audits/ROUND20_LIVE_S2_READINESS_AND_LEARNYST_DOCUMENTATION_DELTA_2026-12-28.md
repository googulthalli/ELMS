# Round-20 — Live S2 Readiness, Learnyst Documentation Delta and Execution Handoff

**Observed:** 2026-12-28 UTC  
**Repository:** `googulthalli/ELMS` — canonical KVR Studies web + Android application repository  
**Product:** KVR Studies  
**Disposition:** Research and delivery-readiness correction only. No application code or runtime behavior changed.

## 1. Executive disposition

The next meaningful product milestone remains the first synthetic KVR learner journey, but the repository is **not ready for attempt, answer, scoring, or result implementation**. Issue #26 remains OPEN and explicitly BLOCKED on product/technical decisions. The architecture direction is accepted (Django + DRF modular monolith, server-rendered-first web, Kotlin/Compose Android, PostgreSQL 18 candidate), but the business contract for the first exam and practice attempt is not frozen.

A current official Learnyst documentation review strengthens the benchmark in a few areas: learner resume/timer edge cases, question-pool reuse and editorial workflow, grouped questions, result metric definitions, review/bookmark behavior, role separation, payment webhook recovery, and the current public import limits. These are competitor observations, not requirements to copy. No Learnyst feature is treated as permission to integrate Learnyst or another vendor.

**The implementation environment is the immediate execution blocker in this session:** GitHub read/write actions are available, but there is no mounted ELMS checkout, terminal/shell, Python execution against the repository, or coding-agent runtime exposed. Therefore I cannot perform TDD, run Django tests/migrations, inspect a local diff, or build the app here. I will not use GitHub's file-contents API to author unexecuted database/application code and call it tested. This increment is a reviewed research/contract artifact and a truthful handoff, not a software shipment claim.

## 2. Exact live repository baseline

| Item | Verified value |
|---|---|
| Repository | `googulthalli/ELMS` |
| Default branch | `main` |
| Main HEAD | `743d48e23d3725dcc33f38c6cfd8a79208ab07f1` |
| Integration / audited branch | `research/learnyst-competitor-product-features-2026-12-27` |
| Research HEAD at audit | `0faed0a0c2b00473f82085bd60467172faee5574` |
| Research vs main | 50 ahead / 1 behind |
| Merge base | `9f6be54bdeb803cec3a6b59dff63e53e2fbe0dc8` |
| S1a backend PR | #16 merged to research; merge commit `a284b51bcef48b1cc8f4af376029d3d23ee20054` |
| S1a tested code head | `35bfeea85270eee5dcb2e666fa55ba2e01fd6280` |
| S1a exact-head CI | Run `52230582488`, job `161517253803`, success, 12 tests (settings safety + health probes) |
| Learnyst benchmark PR | #27 merged to research at `0faed0a0c2b00473f82085bd60467172faee5574` |
| S2 tracker | Issue #26 OPEN / BLOCKED |
| S2A-named branch | `implementation/s2a-versioned-question-bank-foundation-2026-12-28` points to the same `0faed0a...` SHA as research; it contains no independent S2 implementation commits. This is a branch-ref observation, not proof of an implementation. |

The exact compare response for main...research reports 50 commits ahead, 1 behind and the merge base above. Do not resolve this divergence by merging/rebasing into main as part of this work. Main remains untouched. PR #1 remains outside this work and must not be merged by an agent.

### Current backend source surface

The recursive tree at research HEAD contains only these backend app paths:

- `apps/backend/apps/__init__.py`
- `apps/backend/apps/platform/__init__.py`
- `apps/backend/apps/platform/apps.py`
- `apps/backend/apps/platform/health.py`
- `apps/backend/apps/platform/tests.py`

The root backend configuration has Django admin and `/health/live`, `/health/ready` routes. The platform app has health probes and safety tests; there is no content/question/catalogue app, no question models, no learner identity journey, and no learner API endpoints in this tree. S1a is a real backend foundation, not a learner feature.

The existing S1a workflow is a pull-request-only backend check for backend/config/docs paths. It verifies a locked Python environment, `uv lock --check`, `uv sync --locked --no-dev`, Django checks and Django tests. It is not a general web/Android/production pipeline. Its successful run must not be extrapolated to later SHAs or new code.

## 3. Repository skills used for this work

The applicable skill files were fetched from `main/.agents/skills` and their procedures applied as source instructions. The host did not demonstrate automatic skill-loader activation; the files were explicitly read and used as operating guidance.

| Skill | SKILL.md SHA |
|---|---|
| repository-discovery | `b62e3ba2f30b44fdcb098545d0bdf9e7e1372478` |
| agentic-engineering-orchestrator | `56a07573ab1209db61be47073e0db4d595afa7ef` |
| task-planning | `299b1fd449a9067c681f153a76a1af9cb0e5668d` |
| product-discovery | `3776f109e5216130e1968cbd4d3c4db5666946e3` |
| specification-contracts | `9797c46dabdacb28eb4e86b2bb11bdabd9158f19` |
| domain-modeling | `4a27aa80260bd1bf2ab2479570f9f28dc0b7f587` |
| tdd-implementation | `b39d748d99bcbd2770813e9d0ab068f070af6c2a` |
| incremental-implementation | `eba09c6bb0e949033214cabbf0b37f1a0de2d2cb` |
| verification-loop | `121871e0214fe505e1e4f0ac09970d51d368324a` |
| code-review | `ebb4c5610835d5746e612026bc509a019d94a045` |
| security-privacy-review | `fef9b4897c3cd96199e5be84b7520376a0edab3e` |
| source-control-governance | `333d65ebdc03d9e75e1d4172b7c0be03b4996143` |
| dependency-evaluation | `0ef165fe419ada980fccb986238a34293b8cfcad` |
| research-source-verification | `c7b451dd9ac381c0dce83e8acd05c139fb2e038e` |
| agent-runtime-discovery | `ddefc42f1ddc17a0191802ecdde6d3b48d9319ab` |
| data-migration-safety | `1a4026cd68ad9a6a2fa5de2f383e455fd4e1e04a` |

Applied sequence: read-only repository discovery and runtime capability discovery; contract and owner-decision inspection; domain and product boundary review; source verification; then incremental/TDD/security/governance stop checks. The TDD and verification skills expressly prohibit claiming tests passed without actual execution evidence.

## 4. Current Learnyst official documentation delta

**Scope:** public Learnyst website, public pricing page and public Help Center articles. Accessed 2026-12-28. This is desk research; no Learnyst account, private admin console, vendor demo, API credentials, commercial quote or independent load/security/accessibility test was available.

### 4.1 Learner test flow and durability risks

The official learner-flow article describes a pre-test instruction page and environment check, question palette states, mark-for-review, section navigation, a submission summary, and a result page. It says reloading/closing returns a learner to the instruction screen and starting again resumes the same attempt with saved answers; the timer continues while away and an expired test ends automatically. A start counts against the attempt limit once.

A critical documented edge condition: on a section's last question, the answer is not considered saved until the learner confirms the section transition with NEXT. Closing/cancelling before that confirmation can leave it unsaved. This is a useful negative test for KVR, not a recommendation to require a manual NEXT click to persist an answer. KVR's intended acknowledgement contract should make a durable save explicit and machine-verifiable.

**KVR acceptance implications:**
- distinguish local selection, request pending, server-accepted and failed/unsynced states;
- never display a saved indicator before durable server acknowledgement;
- test tab close/reload, lost response, duplicate retry, delayed request, last-question transition, section switch and timer expiry;
- ensure timer and attempt state are server-authoritative;
- use a stable idempotency contract rather than treating a repeated page-start action as a new attempt.

Source: [How Your Learners Take a Mock Test](https://support.learnyst.com/how-your-learners-take-a-mock-test).

### 4.2 Question pool and versioning

Learnyst describes a reusable Question Pool with total/used/unused counts, question type/group/tags/difficulty/marks, usage count, correct/incorrect/unanswered insight, and a usage list showing tests that contain a question. Pool questions imported into a test are edited in the pool rather than the test builder. A test can select unused pool questions and confirm the selected list before adding.

Learnyst's public pages establish that reuse and usage visibility exist. They do **not** establish immutable question versions or prove that an edit cannot affect historical attempts. KVR must keep the owner-directed stronger invariant: edits create a new QuestionVersion; published tests and existing attempts continue referencing the immutable versions originally selected.

Sources:
- [Overview of the Question Pool](https://support.learnyst.com/overview-of-the-question-pool)
- [Import Questions from the Question Pool into a Mock Test](https://support.learnyst.com/import-questions-and-answers-from-the-question-pool-for-mock-test)
- [Export a Mock Test's Questions and Answers](https://support.learnyst.com/export-mock-tests-questions-and-answers)

### 4.3 Import and editorial-review workflow

The current official Excel question-pool instructions describe a template, upload, import, review of detected errors/missing parameters, correction, re-verification and a final publish action. The Word question-pool instructions describe a Word template saved as filtered HTML, a supported set of question kinds (multiple choice, numeric, fill-in-the-blanks and essay), tags, difficulty and marking fields, a per-question Errors/Warnings view, exclusion of a row, re-verification and publish. Word-imported questions with images require separate image handling.

The official quiz-import page separately lists pool, approved-question, Word and Excel import and says those import paths work for fill-in-the-blanks, MCQ, numeric and essay. The question-pool export page lists structured columns for marks, negative marks, question type, correct option, explanation, tags and question text; formatted cells may contain HTML alongside text.

**KVR should adopt the workflow pattern, not the vendor implementation:**
1. preserve the original upload byte-for-byte and record its cryptographic hash, size, media type and receipt metadata;
2. parse into a quarantined staging representation with parser/schema version;
3. emit row- and field-specific blocking errors and non-blocking warnings;
4. never execute formulas, macros, HTML, CSS, scripts, remote references or embedded active content;
5. preserve Telugu Unicode combining sequences and permitted math/semantic markup through sanitisation;
6. allow human correction and explicit re-verification;
7. commit to Draft/Needs Review only; approval and publication are separate explicit transitions;
8. create immutable revisions and auditable publish events.

KVR's importer should initially be a controlled CSV/XLSX workflow only if that is the owner-selected launch scope; do not add DOCX/Word import because Learnyst offers it. Its parser and limits must be specified from KVR threat/resource requirements, not copied from competitor limits.

Sources:
- [Import questions from Excel to the question pool](https://support.learnyst.com/import-questions-from-the-excel-to-the-question-pool)
- [Import Questions from Word to the Question Pool](https://support.learnyst.com/import-questions-from-the-word-documents-to-the-question-pool)
- [Import Questions into a Quiz](https://support.learnyst.com/import-questions-to-your-quiz)
- [Export a Mock Test's Questions and Answers](https://support.learnyst.com/export-mock-tests-questions-and-answers)

### 4.4 Current published limits and source conflict

The live official maximum-limits page currently says:
- 9 sections per mock test;
- 550 questions per mock test;
- unlimited questions in a Question Pool;
- 1,000 questions per Excel question-pool import;
- 1,000 questions per Word question-pool import;
- 20 sets per test series and 35 tests per set.

However, the current Word question-pool how-to page says to keep the document under 550 questions. The limits page and task-specific import how-to are inconsistent. Treat the 1,000 pool-import value as the limits-page claim and the under-550 value as the task-specific guidance; obtain vendor confirmation before commercial or capacity decisions. None of these limits is a KVR requirement.

Sources:
- [Maximum allowed limits in Products](https://support.learnyst.com/maximum-allowed-limits-in-products)
- [Import Questions from Word to the Question Pool](https://support.learnyst.com/import-questions-from-the-word-documents-to-the-question-pool)

### 4.5 Groups, question-review roles and auditability

Learnyst documents groups for shared passages/instructions with multiple related questions. It also documents distinct question-setter and reviewer permissions in a review-flow configuration, including separate permissions for creating questions, sending them for review, reviewing, approving/rejecting, and activity tracking with rejection reasons.

KVR implications: retain a first-class shared-stimulus/group concept where required by the actual selected exam/question types; do not flatten passage-dependent items into duplicated text. Keep authoring and approval authority separate in the model and audit events. Do not implement a complex custom-role matrix for MVP until the owner names actual editorial roles; the single owner may initially operate both functions while still recording explicit approval.

Sources:
- [Group Questions in the Question Pool](https://support.learnyst.com/overview-of-test-seriess-lesson-settings)
- [Create custom roles for the Question Review Flow](https://support.learnyst.com/create-a-custom-role-for-a-question-review-flow)
- [Sub-admin permissions explained](https://support.learnyst.com/sub-admin-permissions-explained)
- [Monitor sub-admin activity](https://support.learnyst.com/monitor-activities-of-sub-admin)

### 4.6 Results and learning feedback

The current result-page documentation defines Accuracy as correct ÷ attempted × 100, Percentage as score ÷ total marks × 100, and Percentile as a lookup from a table the provider uploads rather than an automatically calculated population percentile. It also demonstrates separate accounting for marks earned, marks not earned on wrong/skipped questions, and negative marks actually deducted. Topic and difficulty analysis depends on the metadata being present on each question. A separate solution-review guide describes per-question time, cohort average time and overall-correct rates, answer reveal controls, explanations and optional bookmarks/notes.

KVR must not collapse these concepts:
- score, percentage, accuracy, percentile and time are different metrics;
- skipped marks are not automatically score deductions;
- negative marking is a configured rule, not inferred from a generic result page;
- topic/difficulty insights need taxonomy coverage and an explicit denominator;
- cohort comparisons require privacy, minimum cohort-size and release-policy review;
- answer/explanation visibility must follow KVR's own result-release policy.

Sources:
- [Understand Your Learners' Mock Test Result Page](https://support.learnyst.com/understand-your-learners-mock-test-result-page)
- [How Learners Review Solutions and Bookmark Questions](https://support.learnyst.com/how-learners-review-solutions-and-bookmark-questions-in-a-mock-test)

### 4.7 Time, attempts, scheduling and publication

Learnyst documents separate no-duration, overall-duration and per-section-duration modes, along with optional pause and section order selection. It documents configurable maximum attempts and makes used attempts/remaining attempts visible. Mock tests can be free or paid, and published/unpublished states are visible; separate sources describe scheduled tests and result timing. The earlier benchmark already records that parent test-series publication and child-test publication are separate, and should not be conflated.

KVR implication: keep test availability, product entitlement validity, attempt count, timer/expiry and result release as distinct policies and fields. A package being visible does not itself grant access; a purchase/entitlement expiring does not silently rewrite an already active attempt; timing and pause semantics need owner approval and exact state transitions. Do not copy Learnyst defaults.

Sources:
- [Set the Duration of a Mock Test](https://support.learnyst.com/set-up-the-time-duration-for-your-quizzes-for-mock-test)
- [Set the Maximum Number of Attempts for Your Mock Test](https://support.learnyst.com/set-the-maximum-number-of-attempts-for-your-mock-test)
- [Overview of Mock Tests](https://support.learnyst.com/overview-of-the-mock-test)
- [Maximum allowed limits in Products](https://support.learnyst.com/maximum-allowed-limits-in-products)

### 4.8 Commerce, webhooks and integrations

Learnyst's official payment-webhook article says payment-gateway webhooks are used to grant learner access even when the browser does not return to the school after payment. It also describes a failure mode where payment has succeeded but missing/incorrect webhook configuration leaves the learner without access. Its payment setup material requires gateway account/KYC, policy pages, live keys and webhook configuration.

This is useful evidence for the general need for server-verified, idempotent payment reconciliation. It is **not** approval to select a gateway, process money or create entitlements in KVR. For KVR, payment events must be authenticated, replay-safe, idempotent, auditable and reconciled against the provider; client redirects alone cannot grant access.

The public Learnyst FAQ describes SSO broadly as API calls connecting an existing login. The public sources reviewed here do not establish an API schema, authentication specification, scope model, rate limits, versioning, webhook delivery guarantees or an integration contract. Do not infer that a proprietary SSO/API integration can be implemented securely from the FAQ wording alone.

Sources:
- [Payment gateway webhooks: URLs, events and fixes](https://support.learnyst.com/webhooks-for-payment-gateway)
- [Payment gateways in Learnyst: choose and connect one](https://support.learnyst.com/configuring-payment-gateways)
- [Learnyst Platform FAQs](https://support.learnyst.com/learnyst-platform-faqs)

### 4.9 Current public pricing snapshot

The current public pricing page retrieved on 2026-12-28 displays Professional ₹8,999/month, Premium ₹14,999/month and Business ₹49,999/month plus GST, with feature differences such as branded apps, offline downloads, API/SSO and support varying by tier. It also contains USD comparison pricing and advertises a 0% revenue share. This page is a point-in-time public offer, not a binding quote; validate billing period, annual commitment, taxes, add-ons, app-store account ownership and feature entitlement in a dated written quote before any build-vs-buy decision.

Source: [Learnyst Pricing](https://www.learnyst.com/pricing).

## 5. S2 implementation decision

### 5.1 Do not start with attempt code

Issue #26's blockers are material. The following remain unresolved in the current owner record:
- first package/exam stream and question types;
- active-attempt uniqueness and retake policy;
- timed/untimed mode, duration, expiry and pause/accommodation;
- marking scheme, negative marking, floor, precision, rounding and accuracy definition;
- score/answer/explanation release policy;
- supported content languages and editorial approval authority;
- identity/recovery approach;
- privacy and age/minor handling;
- accessibility conformance target.

Technical prerequisites also remain: versioned API and logical data contract; idempotency key scope/fingerprint/retention; answer-revision compare-and-swap; object-level authorization; independent synthetic scoring oracle; migration/rollback and retention ownership.

### 5.2 The earliest viable vertical slice

Once a real coding runtime is connected and the applicable product decisions are frozen, use this sequence:

| Step | Slice | Deliverable | Exit evidence |
|---|---|---|---|
| S2.0 | Contract freeze | Approved first exam/product, question types, identity/access policy and attempt/scoring/result contract | Owner decisions recorded, versioned API/data/state contract, threat/data-flow review |
| S2.1 | Synthetic catalogue/content | Exam taxonomy, Draft/Review/Approved/Published lifecycle, Question + immutable QuestionVersion, one synthetic package and published test | Model/constraint tests; draft invisibility; child publication independent; historical version stable |
| S2.2 | Identity and access | Learner account/session and resource-level authorization | Cross-user negative tests, session expiry/recovery tests, no IDOR |
| S2.3 | Start/resume | Atomic attempt creation/recovery and immutable snapshot | Concurrency, idempotency, expiry and interruption tests |
| S2.4 | Answer persistence | Server-accepted answer revisions and explicit acknowledgement | CAS stale-write tests, duplicate/delayed retry, response-loss recovery |
| S2.5 | Submit/result | One terminal transition and deterministic result | Independent scoring oracle, exact arithmetic tests, concurrent submit and release-control tests |
| S2.6 | Server-rendered web | Supported browser learner flow | End-to-end, keyboard/screen reader, offline/error/retry and Telugu rendering evidence |
| S2.7 | Android parity | Native Kotlin/Compose client against shared API | Pinned toolchain build, API parity, device and TalkBack evidence |

S2.1 is the best first code increment **only after** the data contract's unresolved scope is accepted and a runnable coding environment is available. It should not add speculative question types, imports, public learner routes or attempt behavior. Use only synthetic fixtures. A first schema migration needs an explicit reviewed migration and rollback plan; do not create one through GitHub's raw contents API.

### 5.3 Scope guardrails

- No direct import-to-publish path. Original source evidence, staged validation, human correction/review and explicit publication are required.
- No mutable answer key in a published test or attempt.
- No client-controlled score, timer, access grant or learner identity.
- No public learner/API endpoint until identity and object-level authorization exist.
- No automatic language selection from browser/device/location.
- No Word importer, OCR, AI question generation, proctoring, leaderboard, video/community, analytics warehouse or specialist visual renderer in the first slice absent a first-launch requirement.
- No Redis, task queue, microservice or new dependency without an evidence-backed need and dependency/licence review.
- No PostgreSQL production integration until host/backup/restore and CI strategy is approved.
- No real learner data, live payment, public deployment or release under this work.

## 6. Stop gates and required next evidence

| Gate | Status | Required action |
|---|---|---|
| S2 / Issue #26 | OPEN / BLOCKED | Record the owner decisions listed in §5.1 and technical contracts before dependent behavior is encoded. |
| D-01 / Issue #5 | OPEN | Complete current implementation baseline, supported client/runtime scope, content/schema contract, delivery commands and named decision owners. |
| T5 / Issue #3 | NOT COMPLETE | Verify exact direct/transitive/native dependencies, hashes, provenance, licences, fonts/assets/data and distribution/runtime obligations. |
| T6 / Issue #4 | Phase B BLOCKED | Exact phrase `AUTHORIZE T6 STATIC JSON-SCHEMA VALIDATION` plus T5 evidence for that validator is required even for the narrow static schema validation. It does not authorize rendering, builds, smoke tests or CI. |
| Governance / Issue #14 | OPEN | Owner/admin must set and test research/main protection, independent approval and bypass policy; this session's GitHub action surface cannot write rulesets. |
| sqlparse / Issue #17 | OPEN residual risk | Review the unmaintained transitive dependency before user-controlled SQL features and production. |
| Hosting/database/backup | OPEN | Select environment and PostgreSQL strategy; prove migration and backup/restore. |
| Android S1b | OPEN | Freeze toolchain/minimum device/API matrix and create a reproducible build. |
| Public release | NOT AUTHORIZED | Separate security/privacy/legal/accessibility/operations/commercial approval and rollback evidence. |

### 6.1 Runtime capability required to resume implementation

Provide a connected coding environment that exposes:
- the actual ELMS checkout at the selected isolated branch;
- shell/terminal and filesystem access;
- the pinned `apps/backend` Python/uv environment;
- ability to run the existing GitHub workflow-equivalent checks and focused Django tests;
- ability to inspect the exact diff, create migrations, run tests on synthetic local data and capture logs;
- controlled Git push/PR creation to the research branch, with main unavailable for writes.

A GitHub file API alone is not an adequate substitute for executing Django model/migration code. Once that environment is present, re-run runtime discovery; do not assume another IDE/provider shares the same capabilities.

## 7. Verification and change provenance for this increment

- Live GitHub repository, refs, recursive research tree, exact branch compare and current Issue #5/#26 were inspected.
- S1a source files, Python manifest/lock and backend workflow were fetched from the research branch.
- Applicable skills were fetched from `main/.agents/skills` and used as listed in §3.
- Official Learnyst pricing and Help Center pages listed in §4 were retrieved on 2026-12-28.
- No local `git status`, shell command, Python test, Django check, migration, application build, Android build, security scan, renderer or T6 validator was run in this session.
- No dependencies, app code, CI, branch rules, CODEOWNERS, secrets, production data, payment provider or cloud resource were changed.
- Main was not modified. PR #1 was not merged. The old-base stacked PR chain was not modified.

**Completion status:** research delta and S2 readiness correction authored; application implementation remains blocked by owner-policy inputs and unavailable executable runtime. Do not label this PR a code implementation, passing test run, pilot or release.

## 8. Primary source register

All items below are official Learnyst public pages accessed 2026-12-28:

1. [Pricing](https://www.learnyst.com/pricing)
2. [Overview of Mock Tests](https://support.learnyst.com/overview-of-the-mock-test)
3. [How Your Learners Take a Mock Test](https://support.learnyst.com/how-your-learners-take-a-mock-test)
4. [Overview of the Question Pool](https://support.learnyst.com/overview-of-the-question-pool)
5. [Import questions from Excel to the question pool](https://support.learnyst.com/import-questions-from-the-excel-to-the-question-pool)
6. [Import Questions from Word to the Question Pool](https://support.learnyst.com/import-questions-from-the-word-documents-to-the-question-pool)
7. [Import Questions into a Quiz](https://support.learnyst.com/import-questions-to-your-quiz)
8. [Import Questions from the Question Pool into a Mock Test](https://support.learnyst.com/import-questions-and-answers-from-the-question-pool-for-mock-test)
9. [Export a Mock Test's Questions and Answers](https://support.learnyst.com/export-mock-tests-questions-and-answers)
10. [Maximum allowed limits in Products](https://support.learnyst.com/maximum-allowed-limits-in-products)
11. [Group Questions in the Question Pool](https://support.learnyst.com/overview-of-test-seriess-lesson-settings)
12. [Create custom roles for the Question Review Flow](https://support.learnyst.com/create-a-custom-role-for-a-question-review-flow)
13. [Sub-admin permissions explained](https://support.learnyst.com/sub-admin-permissions-explained)
14. [Monitor sub-admin activity](https://support.learnyst.com/monitor-activities-of-sub-admin)
15. [Understand Your Learners' Mock Test Result Page](https://support.learnyst.com/understand-your-learners-mock-test-result-page)
16. [How Learners Review Solutions and Bookmark Questions](https://support.learnyst.com/how-learners-review-solutions-and-bookmark-questions-in-a-mock-test)
17. [Set the Duration of a Mock Test](https://support.learnyst.com/set-up-the-time-duration-for-your-quizzes-for-mock-test)
18. [Set the Maximum Number of Attempts for Your Mock Test](https://support.learnyst.com/set-the-maximum-number-of-attempts-for-your-mock-test)
19. [Payment gateway webhooks: URLs, events and fixes](https://support.learnyst.com/webhooks-for-payment-gateway)
20. [Payment gateways in Learnyst: choose and connect one](https://support.learnyst.com/configuring-payment-gateways)
21. [Learnyst Platform FAQs](https://support.learnyst.com/learnyst-platform-faqs)

---
