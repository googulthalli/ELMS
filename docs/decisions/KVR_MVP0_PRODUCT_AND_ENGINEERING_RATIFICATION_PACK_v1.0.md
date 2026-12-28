# KVR Studies — MVP 0 Product and Engineering Ratification Pack

**Document ID:** KVR-DECISIONS-MVP0-001  
**Version:** 1.0  
**Date:** 2026-12-28 UTC  
**Status:** PROPOSED — OWNER REVIEW REQUIRED — NOT AN IMPLEMENTATION AUTHORIZATION  
**Repository:** `googulthalli/ELMS`  
**Working branch:** `execution/round17-mvp0-ratification-pack-2026-12-28`  
**Base branch:** `research/learnyst-competitor-product-features-2026-12-27`  
**Base SHA:** `cf7340f8104793d95a13ec3db13aeb9c6382b879`

## 1. Purpose

This is a compact decision instrument for moving KVR Studies from approved architecture direction to a first testable and eventually saleable release. It consolidates unresolved decisions already recorded in:

- [Product Owner Direction and MVP 0 Scope](../../IDEATION/AGENTS%20PROPOSED%20PRODUCT%20OVERALL%20FEATURES/KVR_STUDIES_PRODUCT_OWNER_DIRECTION_AND_MVP0_SCOPE_v1.0.md)
- [Requirements Traceability and Owner Decisions](../../IDEATION/AGENTS%20PROPOSED%20PRODUCT%20OVERALL%20FEATURES/KVR_REQUIREMENTS_TRACEABILITY_AND_OWNER_DECISIONS_v1.0_DRAFT.md)
- [Practice Attempt Contract v1.0](../contracts/KVR_MVP0_PRACTICE_ATTEMPT_CONTRACT_v1.0.md)
- [Practice Attempt Contract Addendum v1.1](../contracts/KVR_MVP0_PRACTICE_ATTEMPT_CONTRACT_ADDENDUM_v1.1.md)
- [ADR-0002 application architecture](../adr/ADR-0002-proposed-kvr-studies-application-architecture.md)
- [ADR-0003 backend runtime](../adr/ADR-0003-python-backend-runtime-and-toolchain.md)

It does not replace those sources and does not implement or approve a business rule. Blank owner fields are deliberate. Recommendations are suggestions only; they do not become defaults until the owner records an explicit decision.

## 2. Decision status vocabulary

| Status | Meaning |
|---|---|
| OPEN | Owner/technical owner decision still required. |
| ACCEPTED | Explicitly approved by the named decision owner and recorded with date/rationale. |
| DEFERRED | Explicitly excluded from the first release, with a revisit trigger. |
| BLOCKED | Cannot be implemented until a prerequisite or separate gate passes. |
| NOT APPLICABLE | Owner confirms the decision does not apply to the chosen scope. |

A recommendation is not an approval. Do not change a row to ACCEPTED because an agent or developer prefers it.

## 3. First release boundary

The existing owner direction describes a single owner-operated academy for AP and Telangana competitive exam learners, with a web application and Android learner client backed by one authoritative service. It does not identify the first saleable exam products or their exact question/content profile.

### 3.1 Launch offer decisions

| ID | Required owner decision | Safe planning recommendation (not adopted) | Engineering dependency | Status | Owner decision / rationale |
|---|---|---|---|---|---|
| MVP-01 | Select first one to three exam streams | Start with the stream(s) for which reviewed content is already available and can be maintained. | Catalogue taxonomy, content model, question fixtures, product pages | OPEN | |
| MVP-02 | Select first paid package(s), price and validity | One clearly defined standalone package first; do not introduce recurring billing without an explicit business case. | Product/order/entitlement model and commerce | OPEN | |
| MVP-03 | Confirm the initial question types | Consider single-correct MCQ as a deliberately narrow first type; exclude multi-select, numeric and subjective until separately specified. | Question schema, import validator, evaluator and exam player | OPEN | |
| MVP-04 | Confirm initial subject/language set | Expose only content with reviewed Telugu/English quality; language selection must remain explicit. | Content availability, search, web/Android UI, typography | OPEN | |
| MVP-05 | Define content readiness and editorial authority | A named human approves question, options, answer key, explanation, source and version before publication. | Editorial roles, import workflow, immutable versions and audit trail | OPEN | |
| MVP-06 | Confirm what constitutes first-revenue acceptance | Define the end-to-end purchase or free-enrolment journey and operational responsibilities. | Checkout, entitlement, support and analytics | OPEN | |

### 3.2 User journeys

Before implementation, confirm which of these are in the initial release:

| Journey | Proposed first-release inclusion | Decision |
|---|---|---|
| Public product information and catalogue | Essential for a saleable public web product | OPEN |
| Learner registration/sign-in and account recovery | Needed for owned attempts and purchase entitlement | OPEN |
| Browse/enrol into one synthetic or free package | First engineering vertical slice | OPEN |
| Start/resume, answer/save, submit and view result | Core test delivery journey after attempt policy is ratified | OPEN |
| Excel/CSV question import and human review | Essential content-operations candidate; may be staged after first synthetic exam flow | OPEN |
| Web checkout, refunds and entitlement reconciliation | Required for paid launch; must not be simulated as production commerce | OPEN |
| Android consumption journey | Architecture direction approved; exact feature parity and Play policy remain open | OPEN |
| Advanced analytics, social/community, AI authoring and automation | Defer unless a specific first-release need is validated | OPEN |

## 4. Practice attempt policy — required before attempt implementation

The current attempt contract v1.0 and v1.1 addendum are DRAFT. The rows below are product-owner choices; technical implementation must map the accepted rules into testable invariants.

| ID | Required decision | Options to consider | Recommendation for discussion only | Status | Owner decision / rationale |
|---|---|---|---|---|---|
| ATT-01 | Attempts per learner and test/version | One active attempt; multiple explicit slots; unrestricted concurrent attempts | One resumable active attempt per learner and published test version, with retakes governed separately | OPEN | |
| ATT-02 | Retake policy | No retake; unlimited; limited count; scheduled retakes | Explicitly separate retake permission from concurrent active-attempt policy | OPEN | |
| ATT-03 | Practice mode | Untimed; timed; both per test policy | Allow the content owner to choose per published test, never infer from UI defaults | OPEN | |
| ATT-04 | Duration and deadline | No duration; fixed duration; window with separate open/close | Timed tests need an immutable duration and server-derived deadline | OPEN | |
| ATT-05 | Expiry behavior | Score saved answers; leave expired unscored; other rule | Decide explicitly; expiry must not silently mean submit or score | OPEN | |
| ATT-06 | Pause/resume and accommodations | No pause; limited pause; approved extension/accommodation | Define accommodation route before enabling timed learner activity | OPEN | |
| ATT-07 | Submission/result release | Immediate score; delayed score; score first then explanations; manual release | Separate score, correct-answer and explanation release states | OPEN | |
| ATT-08 | Answer correction after save | Replace latest; revision history; lock after section/time | Keep server-side accepted revision and reject stale concurrent writes | OPEN | |

### 4.1 Scoring policy

| ID | Required decision | Options / definition required | Recommendation for discussion only | Status | Owner decision / rationale |
|---|---|---|---|---|---|
| SCORE-01 | Correct-answer award | Exact mark values and allowed precision | Store as exact decimal or integer-scaled units | OPEN | |
| SCORE-02 | Incorrect-answer penalty | Exact penalty magnitude and applicability by question type | Explicitly state penalty as a non-negative magnitude to subtract | OPEN | |
| SCORE-03 | Negative-score floor | No floor; zero floor; per-test floor | Make the floor explicit in an immutable marking-rule version | OPEN | |
| SCORE-04 | Unanswered treatment | Zero; other treatment | State separately from incorrect answer | OPEN | |
| SCORE-05 | Partial credit | Supported or excluded for initial question types | Exclude until a question type and deterministic evaluator are approved | OPEN | |
| SCORE-06 | Precision and rounding | Decimal places, rounding mode, stage of rounding | Avoid binary floating-point as score authority; round only at documented stage | OPEN | |
| SCORE-07 | Accuracy metric | Numerator/denominator and display rounding | Do not publish a generic accuracy number until denominator is fixed | OPEN | |
| SCORE-08 | Result contents | Score, attempted/correct/incorrect/unanswered, solution release | Version result calculation provenance and keep explanation release policy separate | OPEN | |

## 5. Identity, commerce and platform

| ID | Required decision | Options to consider | Recommendation for discussion only | Status | Owner decision / rationale |
|---|---|---|---|---|---|
| ID-01 | Web identity method | Django sessions/password; email OTP; social login; external identity service | Prefer the least complex safe Django-native option pending recovery, abuse and support analysis | OPEN | |
| ID-02 | Account recovery and verification | Email verification, reset flow, phone OTP, support-assisted | Do not rely on phone OTP without delivery, cost and SIM-swap threat assessment | OPEN | |
| COM-01 | Web payment gateway | Owner-operated provider choices and settlement needs | Choose only after fees, settlement, refund, webhook signature and support comparison | OPEN | |
| COM-02 | Refund/cancellation policy | Full/partial/no refund by conditions | Owner/legal must define before paid checkout | OPEN | |
| COM-03 | Entitlement validity | Lifetime; fixed period; scheduled activation; access window | Persist explicit UTC start/end and separate product validity from test window | OPEN | |
| AND-01 | Android launch commerce | Consumption-only; approved Play billing; other compliant route | Treat Android as consumption-only candidate until current Play rules and business implications are reviewed | OPEN | |
| AND-02 | Minimum supported Android API/device matrix | Evidence from target learner devices | Do not choose minSdk from developer convenience alone | OPEN | |
| AND-03 | Android release channel | Internal test; closed testing; production Play listing; other distribution | Internal testing first, after signing/toolchain and tester support are ready | OPEN | |

## 6. Data protection, accessibility and operations

| ID | Required decision | Recommendation for discussion only | Status | Owner decision / rationale |
|---|---|---|---|---|
| GOV-01 | Age/minor access policy and any parental-consent handling | Do not infer age policy; obtain product/legal review before real learner accounts | OPEN | |
| GOV-02 | Privacy notice, lawful basis, retention, export and deletion policy | Define data classes, purpose, retention and deletion before production learner data | OPEN | |
| GOV-03 | Staff roles, support access and audit trail | Least privilege; separate owner, content reviewer, commerce and support capabilities | OPEN | |
| A11Y-01 | Accessibility conformance target | Adopt a measurable web/mobile accessibility target and test matrix; WCAG 2.2 AA is a proposal, not yet approved | OPEN | |
| A11Y-02 | Telugu/English platform and content acceptance | Test actual glyph shaping, line breaking, MathML/screen reader and TalkBack on supported devices | OPEN | |
| OPS-01 | Support hours and response commitment | Publish only what the owner can consistently operate | OPEN | |
| OPS-02 | Initial service availability/support target | Set from pilot capacity and measured baseline, not arbitrary marketing promise | OPEN | |
| OPS-03 | Recovery objectives (RPO/RTO) | Decide acceptable data loss/downtime and then design backup/restore tests | OPEN | |
| OPS-04 | Incident owner and escalation | Name a human owner and a learner communication path before public launch | OPEN | |
| OPS-05 | Release and rollback authority | Human release owner approves public release; rehearse rollback/forward recovery | OPEN | |

## 7. Technical-owner decisions and separate gates

These are not all product-owner choices. The technical owner must record evidence and an implementation mapping, with product/legal/operations involvement where needed.

| ID | Decision / gate | Required evidence or output | Current status |
|---|---|---|---|
| TECH-01 | API authentication/session contract | Session/token lifecycle, CSRF, object-level authorization and abuse controls; test positive/negative ownership access | OPEN |
| TECH-02 | Logical/physical data model | ERD/data dictionary, immutable version boundaries, uniqueness and foreign-key invariants | BLOCKED by product policy |
| TECH-03 | Idempotency and concurrency | Atomic start/save/submit, canonical fingerprint, retry retention, answer revision compare-and-swap | BLOCKED by ATT/SCORE decisions |
| TECH-04 | PostgreSQL integration | Exact server compatibility, driver/lock, migrations, backup/restore and CI tests | DEFERRED; production DB candidate only |
| TECH-05 | Android toolchain | Exact AGP/Gradle/JDK/Kotlin/Compose pins, SDK install and real build evidence | OPEN; no Android app exists |
| TECH-06 | Design system and screen specifications | Page/route inventory, tokens, responsive states, empty/error/loading/saved states and accessible semantics | OPEN |
| TECH-07 | Content schema and import contract | Canonical versioned schema, diagnostics, provenance, migration/compatibility and approval lifecycle | OPEN |
| TECH-08 | Operations and hosting topology | Host, region, TLS termination, trusted proxies, secrets, DB, object storage, email, backups and cost ceiling | OPEN |
| TECH-09 | Dependency inventory and approval | Exact direct/transitive/native versions, upstream, digest, licence, assets/fonts/data rights and maintenance | BLOCKED by T5 / Issue #3 |
| TECH-10 | P0 renderer validation | T5 complete plus exact written authorization and isolated offline validation scope | BLOCKED by T6 / Issue #4; do not execute |
| TECH-11 | Repository governance | Research branch protections, independent approval, real observed checks, bypass review | OPEN; owner/admin action on Issue #14 |
| TECH-12 | Dependency residual risk | sqlparse lifecycle risk disposition before production; no user-controlled parsing | OPEN; Issue #17 |

## 8. Recommended delivery gates

This sequence is a plan, not permission to execute gated actions.

| Gate | Completion evidence | May proceed to |
|---|---|---|
| G0 — Product scope ratification | MVP-01…06 and inclusion/exclusion decisions recorded | Freeze first product/content scope |
| G1 — Attempt policy ratification | ATT-01…08 and SCORE-01…08 accepted or explicitly deferred | Finalise attempt contract v1.2 and independent test oracles |
| G2 — Privacy/accessibility/operations baseline | GOV/A11Y/OPS decisions recorded with owners | Approve data classes, UX accessibility and operational design |
| G3 — Technical contract freeze | API, schema, data model, evaluator, idempotency and migrations reviewed | Backend implementation increments |
| G4 — Engineering implementation | Focused tests, exact-head CI, code review and reproducible build evidence | Integrated web and Android clients |
| G5 — Renderer readiness | T5 accepted and separate explicit T6 authorisation completed | Only approved P0 static validation/rendering tasks |
| G6 — Pilot readiness | End-to-end journey, support, security, accessibility, device, observability and backup/restore evidence | Limited human-authorized pilot |
| G7 — Public release | Exact artifact identity, release approval, rollback/recovery and legal/commercial review | Public launch |

## 9. Owner response record

Copy this section into the review and fill it in. Partial decisions are acceptable; undecided rows stay OPEN. Avoid sharing secrets, bank details or personal learner data here.

| Decision group | Owner outcome | Owner / approver | Date | Rationale / constraints |
|---|---|---|---|---|
| First products and streams (MVP) |  |  |  |  |
| Question types/content languages |  |  |  |  |
| Attempt/timing/retake/expiry |  |  |  |  |
| Marking/scoring/result release |  |  |  |  |
| Authentication/recovery |  |  |  |  |
| Commerce/Android billing |  |  |  |  |
| Privacy/age/accessibility |  |  |  |  |
| Support/RPO/RTO/operations |  |  |  |  |

## 10. Explicit non-authorizations

This document does not authorize:
- Any production learner data, payment processing, public hosting, cloud spend, domain/DNS, app signing or public web/Play release.
- A payment gateway, authentication vendor, hosting provider, database deployment, Android minSdk or new package selection.
- T5 closure, dependency installation, T6 Phase B, schema validator execution, rendering or visual smoke tests.
- Changes to branch protection, repository permissions, secrets, Actions workflows or CODEOWNERS.
- Merging this PR, PR #1 or any other protected/integration PR.
- Implementation of an unresolved attempt, timing, scoring, result, refund, privacy or accessibility policy.

The product owner may approve decisions in this pack independently of those technical/security/release gates. Such approval does not automatically open them.

## 11. Revision history

| Revision | Date | Summary |
|---|---|---|
| 1.0 | 2026-12-28 | Consolidated product, attempt, scoring, identity, commerce, Android, privacy, accessibility, operations and technical-owner decisions into one reviewable ratification instrument. No decisions were adopted and no application behavior was changed. |
