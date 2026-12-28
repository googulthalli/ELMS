# KVR Studies — Learnyst Benchmark and S2 Shipment Delivery Contract

**Document ID:** KVR-RESEARCH-LEARNYST-S2-001  
**Version:** 1.0  
**Research snapshot:** 28 December 2026 (Asia/Kolkata)  
**Repository:** `googulthalli/ELMS` — canonical KVR Studies web + Android application  
**Working branch:** `execution/round18-learnyst-benchmark-and-s2-delivery-contract-2026-12-28`  
**Base / audited branch:** `research/learnyst-competitor-product-features-2026-12-27`  
**Base SHA:** `77137c7e632845768aaa449bc85141cea4a14049`  
**Status:** Research-backed delivery recommendation; product/technical owner decisions remain explicit gates  
**Authority:** Accepted ADR-0002 architecture direction; owner direction and MVP 0 scope; PR #25 merged decision instrument (blank decision rows remain OPEN); Issue #26

---

## 1. Executive direction

KVR Studies should compete with Learnyst on the workflows its public product documents clearly support—exam-like mock tests, reusable question pools, controlled test-series publication, bulk question import/re-verification, learner results and question-level operational insight—then differentiate through stronger correctness, content provenance, Telugu/English quality, accessible exam delivery and dependable low-bandwidth recovery.

The immediate product is **one owner-operated competitive-exam preparation academy**, sold directly to learners through one website and one Android app backed by one authoritative service. It is not a multi-academy SaaS platform. The accepted architecture is a Django + Django REST Framework modular monolith, server-rendered-first web, native Kotlin/Jetpack Compose Android, and PostgreSQL 18 as an initial database candidate. ADR-0002 approval does not settle the remaining product policies, production database integration, hosting, payment provider, renderer or deployment decisions.

**Shipment target:** one real end-to-end KVR learner journey, not another architecture-only milestone:

1. discover a published KVR practice product;
2. establish authenticated identity and valid access;
3. start or resume an eligible attempt;
4. save and recover answers;
5. submit once;
6. retrieve an explainable result;
7. review permitted solutions and identify weak topics.

The first engineering proof uses synthetic content and synthetic access. It does not imply production learner data or a public launch.

## 2. Research method and confidence

This benchmark was conducted against Learnyst's public product/pricing pages and official Help Center material available on 28 December 2026. The evidence supports **documented product capability and described workflows**. It does not prove the implementation's internal design, uptime, security, exact plan entitlement for every account, actual concurrency performance or how the features behave under network faults.

No paid Learnyst tenant, sales demo, API credential, private API reference or direct integration was used. No Learnyst system was accessed or tested. Vendor statements are attributed as vendor statements. Where public pages conflict, the conflict is retained rather than resolved by guesswork.

### Confidence vocabulary

- **Documented:** an official Learnyst help page describes the workflow or behaviour.
- **Advertised:** Learnyst's public product/pricing page markets the feature.
- **Plan-dependent:** public pricing indicates tier restrictions or limits.
- **Not established:** the reviewed public pages do not prove the feature; this is not evidence of absence.
- **Needs live validation:** documentation is inconsistent, ambiguous or insufficient to define operational edge cases.

## 3. Learnyst capability findings

### 3.1 Exam-like mock-test experience — documented

Learnyst describes a learner path with product access, instructions, an environment check, a test window, a timer, sections, previous/next navigation, question palette, mark-for-review, clear answer and final submit. The palette distinguishes not visited, not answered, answered, marked for review and answered-plus-marked. [Learner mock-test walkthrough](https://support.learnyst.com/how-your-learners-take-a-mock-test)

The same guide says a learner who closes or reloads the page is returned to the instructions page; starting again resumes the same attempt with saved answers. The timer continues while the learner is away and the attempt ends automatically when it reaches zero. The guide also says the attempt count is consumed once, not again on each resume. These are useful behavioural benchmarks, but KVR must independently prove persistence, retry and expiry correctness with failure-injection tests.

Learnyst's public documentation also distinguishes duration choices: no duration, overall test duration, section duration, section selection and pause behaviour. Maximum-attempt configuration is separately documented. [Duration configuration](https://support.learnyst.com/set-up-the-time-duration-for-your-quizzes) · [Mock-test attempt limits](https://support.learnyst.com/set-the-maximum-number-of-attempts-for-your-mock-test)

**KVR implication:** deliver a test-player state model with server-authoritative time and server-confirmed save state; do not treat a button click, local timer or optimistic browser update as durable evidence.

### 3.2 Reusable Question Pool — documented

Learnyst's Question Pool is a reusable repository. Its help material describes question type, question group, tags, difficulty, marks, used count, correct/incorrect/unanswered learner distribution, question insight and a question usage list. Questions can be manually authored or imported from Excel/Word, then reused in quizzes. [Question Pool overview](https://support.learnyst.com/overview-of-the-question-pool)

Pool questions imported into a quiz are edited in the pool rather than the quiz builder. [Editing pool questions](https://support.learnyst.com/edit-questions-in-the-question-pool)

**KVR implication:** the authoritative question library must be separate from a test; test versions must reference immutable question versions. Editing a reusable question must not silently alter a previously published paper or an existing attempt. Include usage references and basic answer distribution in the content-admin experience.

### 3.3 Bulk question import and review — documented

Learnyst's Excel-to-pool guide describes a sample template, upload/import, review of detected errors or missing parameters, correction, Re-Verify and an explicit Publish action. [Excel import workflow](https://support.learnyst.com/import-questions-from-the-excel-to-the-question-pool)

Its Word-to-pool documentation describes a template-driven conversion/import workflow and supports multiple question types. [Word import workflow](https://support.learnyst.com/import-questions-from-the-word-documents-to-the-question-pool)

**KVR implication:** question import is a controlled editorial workflow, not direct spreadsheet-to-live-content insertion. The minimum KVR workflow should have immutable source upload, typed parsed records, row/field diagnostics, a review/editor surface, explicit correction/exclusion, re-verification and a separate authorised commit as Draft/Needs Review. Publishing must remain a separate approval step.

**Important distinction:** the public Learnyst pages reviewed do not establish security-grade sanitisation of untrusted HTML/markup, immutable original-file retention, a content-transformation audit trail or idempotent interrupted-import recovery. Those are additional KVR requirements; do not claim Learnyst provides them.

**Limit inconsistency:** the existing KVR competitor register records a Learnyst Word-import guide instruction to keep a Question Pool batch under 550 questions, while a separate maximum-limits page lists up to 1,000 questions for Excel/Word Question Pool imports and 550 questions per Mock Test. This requires a live tenant/vendor confirmation before using either figure as a contractual limit. Do not encode a Learnyst-derived limit in KVR.

### 3.4 Test Series → Set → Test and publication — documented

Learnyst describes a test series as the sellable/enrollable product, sets as groupings, and tests as timed assessments with their own sections, questions and settings. [Test Series overview](https://support.learnyst.com/overview-of-test-series)

It explicitly warns that publishing the series does not publish the individual tests: each child test remains unpublished until separately published. [Publish a Test Series](https://support.learnyst.com/publish-your-test-series-for-the-very-first-time)

It supports Live, Coming Soon, Scheduled and Unpublished quiz/test states, including a scheduled start/end window and a separately scheduled result release. [Publish, schedule and unpublish](https://support.learnyst.com/publish-schedule-and-unpublish-your-quiz)

Learnyst also documents content dripping by learner-enrolment date or fixed start date, with each test released according to the chosen schedule. [Content dripping](https://support.learnyst.com/enable-content-dripping-for-test-series)

**KVR implication:** catalogue visibility, product availability, test publication, attempt-open window and entitlement validity are separate concepts. Model and test them independently. Parent publication must never accidentally expose an unpublished child test. Content-drip release is a later capability unless the first commercial package requires it.

### 3.5 Results and learning analytics — documented

Learnyst's learner result documentation describes score after negative marking, attempted-question accuracy, total-mark percentage, correct/incorrect/skipped breakdown, time analysis, question report, topic report derived from tags, difficulty-level analysis and learner comparison. [Mock-test result page](https://support.learnyst.com/understand-your-learners-mock-test-result-page)

The Help Center also documents score reports and CSV export workflows for mock tests and test series. [Score reports and exports](https://support.learnyst.com/get-the-course-quiz-report-of-learners)

Its Quiz Insights guide describes group-level average/highest score, score distribution, average time, completion status and analysis by first or latest attempt. [Quiz Insights](https://support.learnyst.com/analyse-test-performance-with-quiz-insights)

**KVR implication:** results must show more than a total score, but every metric needs an explicit formula and release rule. Topic reports depend on valid topic tags; difficulty insights depend on consistent difficulty classification. Do not publish percentile/rank unless cohort definition, sample-size threshold, privacy and calculation are approved.

### 3.6 Product/commerce breadth and pricing — advertised / plan-dependent

Learnyst markets mock tests, test series, bundles, eBooks, course/cohort products, marketing, learner management, roles, reporting and mobile apps. [Learnyst product overview](https://support.learnyst.com/products-in-learnyst-overview)

Its current public `/pricing` page shows (monthly figures plus GST unless stated):
- Launcher: ₹1,250/month when billed annually at ₹15,000 + GST, with 10% revenue share;
- Professional: ₹8,999/month, 0% revenue share;
- Premium: ₹14,999/month, 0% revenue share, with a branded Android app and offline downloads listed as Premium additions;
- Business: ₹49,999/month, 0% revenue share, with branded Android+iOS apps, L1 DRM, desktop app, UPI Autopay, learner segments, API & SSO listed as Business additions.
The page states annual commitment for branded apps and says apps are published under Learnyst's developer account. [Learnyst public pricing](https://www.learnyst.com/pricing)

**Pricing limitation:** the existing KVR competitor register records a separate `/leap-pricing` route with different plan labels, annual prices and transaction-fee framing. These routes should not be merged into a single price sheet or treated as a fixed quote. Confirm exact plan, region, tax, annual commitment, usage caps, add-ons and ownership terms directly with Learnyst before a commercial comparison.

**KVR implication:** competitor price does not set KVR pricing. The initial KVR business is one academy and one owner, not a white-label SaaS platform. Keep advanced affiliate, DRM, offline video, automation and multi-admin capabilities out of the first engineering critical path unless a real launch need justifies them.

## 4. KVR product decisions derived from the benchmark

### 4.1 Match the exam-preparation baseline

KVR should not ship a thin LMS that happens to contain quizzes. The first commercial product must provide a cohesive exam-preparation loop:

- a catalogue that can represent a free daily test, standalone mock test, test series and study-material package;
- a reusable, governed question bank;
- test/section/question organisation and exam instructions;
- an exam player with accessible navigation and clear question states;
- reliable start/resume, answer acknowledgement and submit/result handling;
- score explanation and permitted solution review;
- basic admin visibility into attempts, test completion and question quality.

The approved first-release scope does not require every exam stream to launch at once. The first one to three saleable streams and first packages remain owner decisions.

### 4.2 Differentiate on trust and content quality

KVR's stronger differentiators should be:

1. **Attempt integrity:** atomic state transitions, idempotent commands, revision checks, deterministic result reproduction and object-level authorization.
2. **Content provenance:** source/rights, language version, human reviewer, answer-key source, immutable published versions and audited corrections.
3. **Telugu/English quality:** operator-selected language; real-font shaping and math/visual rendering checks; no automatic language selection from location.
4. **Question-quality intelligence:** wrong/skip/correct distributions, topic/difficulty coverage, item usage and an editorial correction workflow.
5. **Low-bandwidth resilience:** explicit pending/saved/error/offline states, retry-safe requests and resumable learner workflows.
6. **Owner-operable commerce:** simple products and entitlements with auditable access decisions; no speculative enterprise subsystems.

### 4.3 Explicit feature cut

| Priority | KVR capability | Delivery disposition |
|---|---|---|
| P0 foundation | Public catalogue and free/synthetic product visibility | First learner journey; real sale terms still require owner decisions |
| P0 foundation | Reusable question bank, metadata, question grouping and immutable versions | Minimum content kernel; first question types remain owner decision |
| P0 foundation | Draft/review/approved/published lifecycle and controlled question authoring | Needed to protect answer-key quality |
| P0 foundation | Test → section → question snapshot and explicit child publication | Needed for reproducible attempts |
| P0 foundation | Identity, server-side access decision and learner/resource ownership | No learner-facing attempt before secure identity/access |
| P0 foundation | Start/resume, answer save, submit and result | The first end-to-end learner shipment slice |
| P0 foundation | Minimal result: score components, correct/incorrect/unanswered and permitted explanations | Only after scoring/release policy is ratified |
| P0 quality | Basic question usage and correctness distribution; attempt/completion reporting | Start with minimum actionable owner reports |
| P0/P1 staged | Excel/CSV content import with preview, diagnostics, re-verification and human commit | Can follow synthetic learner flow; no direct publish |
| P1 | Word/DOCX import, advanced paper builder, content dripping, complex product bundles, coupon/affiliate engine | Add only against a measured first-launch need |
| P1 | Rich topic/difficulty/time analytics and exports | Requires quality metadata and approved definitions |
| P1 | PDF/eBook delivery and strong content access controls | Product requirement; exact storage/security implementation remains open |
| P2 | AI authoring, OCR, video/live classes, community, certificates, affiliate marketplace, advanced DRM/proctoring, iOS/desktop apps | Do not displace exam engine and first revenue path |

This prioritisation is a recommendation based on the owner direction and public benchmark, not a change to the approved MVP scope.

## 5. Proposed service boundaries and logical model

Keep the approved modular monolith. These are logical boundaries inside one deployable backend, not a proposal for microservices.

| Module | Owns | Must not own |
|---|---|---|
| Identity & access | Principal, session, recovery, access checks and resource ownership | Product-specific score or content meaning |
| Catalogue & products | Exam taxonomy, product, test series, set, test listing, visibility and publication status | Authoritative attempt timing/scoring |
| Content bank | Question, question version, language, tags, difficulty, source/rights and review | Mutable answer keys inside a running attempt |
| Assessment | Test version, sections, ordered test items, marking-rule reference and attempt eligibility | Payment settlement |
| Attempts | Attempt state, snapshots, accepted answers, revisions, timer/deadline, idempotency | Client-calculated official score |
| Results & insights | Reproducible result, release state, derived reports and question insight | Mutation of submitted attempt answers |
| Commerce & entitlement | Product price/offer, order/payment state, entitlement grants/revocation and reconciliation | Direct client-granted access |
| Operations & audit | Actor/event history, support actions, exports, diagnostics and health | Unrestricted cross-domain bypass |

### 5.1 Invariants that can be implemented without guessing business policy

- An unpublished or unavailable item is not learner-startable.
- Parent product publication does not imply a child test is published.
- A published test references immutable test, question and marking-rule versions.
- An existing attempt continues to reference the snapshot captured at creation; editing the library does not rewrite it.
- Identity and access are derived on the server; a client-supplied learner ID is not authentication.
- Every protected resource read/write is checked against the authenticated principal and resource scope.
- The server is authoritative for accepted answer revisions, deadlines, terminal state and score.
- Duplicate commands cannot create duplicate side effects; stale answer writes cannot silently overwrite a newer accepted revision.
- A success acknowledgement is sent only after the corresponding durable state transition.
- Logs and exports do not expose answer keys, secrets or another learner's personal data beyond the approved purpose.

### 5.2 Decisions that must remain configurable or blocked

No Learnyst default is copied into KVR. Owner decisions are still required for first exams/packages/question types/languages, attempt concurrency and retakes, timed/untimed mode and duration, expiry treatment, pause/accommodation, exact marking/penalty/floor/rounding, score and solution release, identity/recovery, paid entitlement/refund rules, Android commerce and minimum device API, age/minor handling, retention/privacy, accessibility target and support/availability commitments.

The PR #25 ratification pack was merged, but its blank rows are still OPEN. A merged decision form is not the same as accepted decisions.

## 6. Dependency-ordered execution plan

### Gate G0 — Owner and technical contract freeze

**Entry:** owner records partial or complete decisions in the merged ratification pack (or a superseding accepted record).  
**Output:** reviewed attempt contract v1.2 (or equivalent), first test/product definition, supported question type, marking/release policy, identity/recovery policy, data-retention boundary and technical API/data invariants.  
**Stop:** unresolved policy affecting an operation remains OPEN; do not infer a default.

### Slice S2.1 — Synthetic content and catalogue kernel

Create the minimal content/product structures for one synthetic package and one published test, with Draft/Review/Approved/Published separation and immutable versions. Include taxonomy IDs, question grouping, source/provenance fields and a small synthetic fixture. Parent/test visibility must be independently testable. No renderer, T6 Phase B or external dependency is implied.

**Acceptance evidence:** draft/review items cannot be seen or started by a learner; published fixture is discoverable; child publication is independently enforced; published versions are immutable; test fixture and expected answer data are synthetic and traceable.

### Slice S2.2 — Identity and access

Implement the approved Django-native or otherwise approved identity/recovery contract, session lifecycle and object-level authorization. The API contract must be shared with Android. Use synthetic learner accounts only.

**Acceptance evidence:** positive and negative auth tests, expired session behaviour, cross-user ID substitution tests, unauthorized catalogue/attempt/result access tests and safe error/logging checks.

### Slice S2.3 — Start/resume

Implement the ratified attempt uniqueness and retake policy, immutable attempt snapshot and atomic start/resume. Use server time and policy-derived deadline only after the test policy is accepted.

**Acceptance evidence:** same retry returns the same logical outcome; distinct request keys cannot bypass the approved concurrency rule; race tests; process interruption/recovery; exact attempt snapshot provenance.

### Slice S2.4 — Answer persistence

Implement accepted answer revisions and compare-and-swap semantics.

**Acceptance evidence:** acknowledgement after commit; duplicate retries safe; stale updates rejected; out-of-order/delayed requests cannot replace a later accepted revision; another learner cannot read or mutate the answer.

### Slice S2.5 — Submit, scoring and result

Implement one terminal transition and deterministic scoring from approved immutable rules.

**Acceptance evidence:** independent scoring oracle, boundary/rounding/negative-score tests, concurrent submit tests, retry/replay tests, immutable result provenance, result/answer/explanation release enforcement.

### Slice S2.6 — Server-rendered web journey

Implement catalogue → access → attempt → answer/save → submit → result with keyboard, responsive and error/offline states. Make server acknowledgement visible and preserve recoverability.

**Acceptance evidence:** browser E2E on exact commit; keyboard-only workflow; accessible status/error announcements; Telugu/English content shaping tests on supported browser/font matrix.

### Slice S2.7 — Android parity

Implement the native Kotlin/Compose learner journey against the stable shared API; no business rules are duplicated.

**Acceptance evidence:** exact pinned AGP/Gradle/JDK/Kotlin/Compose matrix, reproducible build, min/target SDK and real-device matrix based on audience evidence, Android API contract tests and TalkBack journey.

### Slice S2.8 — Editorial operations and import

Deliver question authoring, template import, diagnostic review, re-verify, safe commit as draft, version history and audit.

**Acceptance evidence:** source file hash and preservation, size/type/resource limits, safe parsing in an isolated bounded process, no formula/macro/remote execution, row/field diagnostics, duplicate handling, idempotent commit, sanitisation tests preserving Telugu combining sequences and math tokens, human review before publication.

### Slice S2.9 — First-revenue commerce and operations

Implement owner-approved product price/validity, checkout, signed provider event handling, entitlement changes, reconciliation, refund rules, exports, support and operations runbooks.

**Acceptance evidence:** provider contract and owner approval, webhook signature/replay/idempotency tests, refund/chargeback entitlement tests, audit, backup/restore rehearsal, privacy/deletion test, incident/support owner and rollback evidence. No provider or payment processing before separate selection/authorization.

### Slice S2.10 — Production and release gates

Complete dependency/asset register (T5), approved renderer validation (T6 only when separately authorized), governance, sqlparse residual-risk disposition, security/privacy/accessibility review, hosting/cost/monitoring/backup/restore and public-release acceptance.

**Acceptance evidence:** exact commit artifact, review, CI and test records, supported browser/device matrix, load and recovery evidence, incident response and rollback. No public deployment is implied by completing documentation.

## 7. Acceptance catalogue — benchmark translated into KVR tests

The following are requirements for test design. Where a row depends on an owner decision, its expected policy outcome must be filled before execution.

| ID | Scenario | Expected invariant / acceptance |
|---|---|---|
| LRN-001 | Learner visits a draft product | Draft is not publicly discoverable/startable. |
| LRN-002 | Series is published while one child test is draft | Parent visibility does not make the child startable. |
| LRN-003 | Test is scheduled in future | Start is rejected before the approved opening instant; displayed schedule is clear and timezone-defined. |
| LRN-004 | Test window has ended | New start is rejected; any already-active attempt follows explicit owner expiry policy. |
| LRN-005 | Learner starts, reloads and resumes | Same eligible attempt is resumed without consuming a second attempt; only after concurrency/retake policy is ratified. |
| LRN-006 | Client goes offline and retries a save | UI distinguishes pending from acknowledged; retry is idempotent; no false saved indicator. |
| LRN-007 | Two tabs save competing revisions | Revision policy is enforced; stale write cannot silently overwrite newer accepted answer. |
| LRN-008 | Timer expires while client is offline | Server deadline governs; terminal/result handling follows explicit expiry policy. |
| LRN-009 | User submits twice concurrently | One terminal state and one result; same outcome is replayed safely. |
| LRN-010 | User changes a question after test publication | Existing published test/attempt snapshots remain unchanged. |
| LRN-011 | User tries another learner's attempt/result ID | Object-level authorization denies disclosure and mutation. |
| LRN-012 | Imported row has missing answer key/invalid marks | Error is located at row and field; commit is blocked until corrected. |
| LRN-013 | Import row contains executable spreadsheet content or active markup | Content is never executed; unsafe representation is rejected or safely neutralised with a visible audit event. |
| LRN-014 | Admin edits a question already used by a published test | A new question version is created; published references remain stable. |
| LRN-015 | Topic tag is missing or ambiguous | Topic insight is marked incomplete; no misleading topic conclusion is generated. |
| LRN-016 | Result release is delayed | Score/answer/explanation visibility follows separate approved release controls. |
| LRN-017 | Telugu question with combining marks is imported and displayed | Source text integrity is preserved; supported fonts/browser/device render readable text. |
| LRN-018 | Learner navigates with keyboard/screen reader | Question number/state, timer, errors, save status and submit controls are programmatically accessible. |
| LRN-019 | Learner has no valid access grant | Protected test/attempt content is denied server-side even if a client retains a URL. |
| LRN-020 | Product order/refund changes entitlement | Access transitions are auditable and replay-safe; only after commerce rules and provider are approved. |

## 8. Open gates and blocker register

| Gate | Current status | Required closure evidence |
|---|---|---|
| MVP 0 owner decisions / PR #25 pack | OPEN | Owner writes decisions into blank rows; recommendations are not accepted by silence. |
| Attempt contract v1.0 + v1.1 | DRAFT | Ratified product policy and technical contract version. |
| D-01 / Issue #5 | OPEN | Current tree baseline, reproducible delivery path, product/schema and client decision evidence. |
| S2 / Issue #26 | BLOCKED on relevant decisions | Advance only the slices whose required policy and contract inputs are settled. |
| T5 / Issue #3 | NOT COMPLETE | Direct/transitive/native deps, digests, licences, fonts, assets, data/tile sources, distribution and owner approval. |
| T6 / Issue #4 Phase B | BLOCKED | Exact narrow authorization plus T5 evidence for static validator; does not authorize renderer/build/CI. |
| Governance / Issue #14 | OPEN | Owner/admin ruleset/reviewer/bypass action; connected action surface cannot write rulesets. |
| sqlparse / Issue #17 | OPEN residual risk | Maintained dependency/framework decision or documented risk acceptance before production. |
| Hosting / PostgreSQL / backup | OPEN | Host topology and DB/backup/restore compatibility decision. |
| Android S1b | OPEN | Exact toolchain and min/target/device decisions, followed by exact-head build evidence. |
| Public launch | NOT AUTHORIZED | Legal/privacy/commercial/security/accessibility/operations/release approval and rehearsed rollback. |

## 9. Do not copy these Learnyst assumptions

- Do not adopt Learnyst's displayed pricing, revenue share, plan limits or developer-account app ownership as KVR's commercial model.
- Do not assume test-series product publication makes all child tests live.
- Do not equate a test's availability window with a learner's product entitlement validity.
- Do not infer pause, timeout, expiry scoring or result release from a competitor's defaults.
- Do not make public leaderboards/percentiles a P0 requirement without privacy, cohort and sample-size decisions.
- Do not bundle course video/live classes/community/DRM as a prerequisite to the first exam-preparation product.
- Do not assume Learnyst sanitises imported markup or provides immutable content provenance because it offers a review screen.
- Do not reuse competitor import-size limits; their own public documentation differs.
- Do not use an unverified API/SSO claim as permission to select or integrate a proprietary service.

## 10. Research source register

All vendor capabilities below are attributed to Learnyst's official pages and Help Center. Accessed 28 December 2026 unless the linked page is otherwise dated.

1. [Learnyst pricing](https://www.learnyst.com/pricing) — plan list, pricing and plan-dependent apps/offline/API/SSO features.
2. [Learnyst LMS overview](https://www.learnyst.com/learning-management-system) — integration categories and LMS positioning.
3. [Learnyst Help Center](https://support.learnyst.com/) — product documentation index.
4. [Mock-test overview](https://support.learnyst.com/overview-of-the-mock-test) — timed/free/paid tests, templates, sections and question types.
5. [Learner mock-test flow](https://support.learnyst.com/how-your-learners-take-a-mock-test) — environment check, exam palette, mark-for-review, resume and timer behaviour.
6. [Question Pool overview](https://support.learnyst.com/overview-of-the-question-pool) — reusable pool, tags, difficulty, usage and learner answer insights.
7. [Excel question-pool import](https://support.learnyst.com/import-questions-from-the-excel-to-the-question-pool) — sample template, error detection, re-verification and publish.
8. [Word question-pool import](https://support.learnyst.com/import-questions-from-the-word-documents-to-the-question-pool) — Word import/template and question review.
9. [Edit Question Pool questions](https://support.learnyst.com/edit-questions-in-the-question-pool) — manual changes and usage list.
10. [Test Series overview](https://support.learnyst.com/overview-of-test-series) — Series → Set → Test hierarchy.
11. [Publish a Test Series](https://support.learnyst.com/publish-your-test-series-for-the-very-first-time) — separate parent and child publication.
12. [Schedule/unpublish a quiz](https://support.learnyst.com/publish-schedule-and-unpublish-your-quiz) — Live/Coming Soon/Scheduled/Unpublished, test windows and result schedule.
13. [Content dripping](https://support.learnyst.com/enable-content-dripping-for-test-series) — fixed or learner-relative release timing.
14. [Quiz duration](https://support.learnyst.com/set-up-the-time-duration-for-your-quizzes) — no duration, overall/section duration and pause.
15. [Mock-test attempt limit](https://support.learnyst.com/set-the-maximum-number-of-attempts-for-your-mock-test) — attempt count and retake UI.
16. [Result-page explanation](https://support.learnyst.com/understand-your-learners-mock-test-result-page) — score, accuracy, percentage and analysis.
17. [Learner score reports](https://support.learnyst.com/get-the-course-quiz-report-of-learners) — report/export operations.
18. [Quiz Insights](https://support.learnyst.com/analyse-test-performance-with-quiz-insights) — aggregate performance insight.
19. [Product types](https://support.learnyst.com/products-in-learnyst-overview) — product catalogue breadth.

## 11. Research limitations and next verification

- This is a desk-research benchmark, not a competitive trial or security assessment.
- Public pricing can change and the two publicly indexed pricing routes have differing packaging; confirm a dated written quote and feature entitlement sheet before any price comparison.
- Product pages do not establish API schemas, authentication, webhook guarantees, data export completeness, rate limits or SSO protocol. Obtain the exact current API/integration specification from Learnyst only if a build-vs-buy evaluation later needs it.
- Public documentation cannot validate save durability, race handling, scale claims, accessibility conformance or offline behaviour across actual devices. Script these into a vendor demo/POC rather than inferring.
- Recheck the Help Center and pricing at commercial decision time; do not treat this snapshot as permanent product truth.

## 12. Change control

This document is a benchmark and delivery contract proposal. It does not:
- ratify blank owner decisions;
- approve exact dependencies, API authentication, hosting, payment provider, app signing or production database;
- authorize T5/T6 Phase B, renderer execution, builds, CI workflow changes, secrets, branch protections or public deployment;
- authorize merging PR #1 or writing to `main).

An implementation slice may proceed only where the source contract, owner decisions, technical inputs and separate gates for that slice are satisfied. Changes are to be isolated, independently reviewed and verified on the exact commit.
