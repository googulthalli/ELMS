# KVR Studies — MVP 0 Practice Attempt Contract

**Document ID:** KVR-CONTRACT-ATTEMPT-001  
**Version:** 1.0 (proposed)  
**Observation date:** 2026-12-28 UTC  
**Status:** DRAFT · TECHNOLOGY-NEUTRAL · OWNER REVIEW REQUIRED  
**Product:** KVR Studies (web + Android)  

> **Revision note (proposed v1.1):** Read this contract together with the [standards-backed hardening addendum](./KVR_MVP0_PRACTICE_ATTEMPT_CONTRACT_ADDENDUM_v1.1.md). The addendum clarifies start concurrency, idempotency atomicity/retention, deadline arbitration, deterministic scoring, API authorization/resource bounds and timed-test accessibility. Where more specific, the addendum controls pending owner and technical-owner review.
**Repository:** googulthalli/ELMS

> This contract defines observable behavior for the first synthetic learner journey. It selects no framework, runtime, database, API protocol, package manager, payment provider or hosting service. It is not implementation or test-execution evidence.

## 1. Purpose and authority

The first independently verifiable shipment slice is:

**Browse one sample package → start a practice attempt → answer and save → submit → receive a deterministic result.**

The backend is authoritative for access, attempt state, timing, accepted answers, final submission and scoring. A client renders the experience and requests changes; it does not grant access, decide that an answer was durably saved, stop the official clock or calculate the authoritative result.

Source precedence:
1. Owner direction and MVP 0 scope.
2. Normative educational-content, math and visual contracts for their respective domains.
3. S0 implementation baseline and its unresolved-decision register.
4. This proposed contract, once accepted by product and technical owners.
5. Stack/toolchain proposals remain candidates, not approvals.

Related sources:
- [Product owner direction and MVP 0 scope](../../IDEATION/AGENTS%20PROPOSED%20PRODUCT%20OVERALL%20FEATURES/KVR_STUDIES_PRODUCT_OWNER_DIRECTION_AND_MVP0_SCOPE_v1.0.md)
- [Requirements traceability and owner decisions](../../IDEATION/AGENTS%20PROPOSED%20PRODUCT%20OVERALL%20FEATURES/KVR_REQUIREMENTS_TRACEABILITY_AND_OWNER_DECISIONS_v1.0_DRAFT.md)
- [S0 implementation baseline](../audits/S0_IMPLEMENTATION_BASELINE_2026-12-28.md)
- [Educational content and visual markup contract](../../IDEATION/AGENTS%20PROPOSED%20PRODUCT%20OVERALL%20FEATURES/KVR_EDUCATIONAL_CONTENT_AND_VISUAL_MARKUP_CONTRACT_v1.0.md)
- [T6 fixture authoring plan](../../IDEATION/AGENTS%20PROPOSED%20PRODUCT%20OVERALL%20FEATURES/fixtures-p0/README.md)

## 2. Scope and exclusions

**Included:** one synthetic published package/test; browse; server-side access check using a synthetic access grant; start/resume; answer/save; submit; retrieve result; immutable content/rule snapshots; retry-safe operations; deterministic server scoring; shared web/Android semantics.

**Excluded:** real payments or provider webhooks; production learner data; public hosting/deployment; framework, database, API protocol, runtime, SDK or package-manager selection; import/editor implementation; renderer execution; T6 Phase B; CI, branch protection, CODEOWNERS, secrets, environments and release-policy changes.

The synthetic access grant proves only the learner journey. It is not a production entitlement or payment implementation.

## 3. Actors and trust boundaries

| Actor | Responsibility | Must not be trusted to |
|---|---|---|
| Learner client (web/Android) | Display catalogue and questions; collect answers; send commands; show acknowledged state/results | Grant access, set official time, decide submission success or calculate final score |
| Authoritative application service | Enforce identity, access, attempt transitions, timing, idempotency, snapshots and scoring | Accept client-supplied answer keys, marks or final scores |
| Content/editorial authority | Approve and publish immutable test/question/rule versions | Rewrite versions captured by attempts |
| Synthetic test harness | Supply deterministic sample content and expected outcomes | Represent real learner, payment or production data |

Every protected read or mutation must be authorised against the authenticated learner and resource ownership/access. A client-provided learner ID is not proof of identity.

## 4. Logical data dictionary

This is a logical contract, not a physical database schema. Physical tables/collections, key formats and storage technology remain open.

| Concept | Minimum meaning | Mutability |
|---|---|---|
| Learner | Authenticated principal and account status | Owned by shared identity service |
| ProductPackage | Published catalogue item, exam/category, language availability, included tests/material and display status | Published revisions are versioned |
| AccessGrant | Learner, resource scope, grant source/type, status and validity interval | Server-controlled; synthetic in this slice |
| Test | Stable identity and catalogue placement | Publication uses immutable versions |
| TestVersion | Instructions, duration, attempt policy, ordering, sections and referenced rule versions | Immutable after publication |
| Question | Stable reusable question identity | Content change creates a new version |
| QuestionVersion | Stem, choices, language, explanation, media references and content-schema version | Immutable after publication |
| AnswerKeyVersion | Correct-answer mapping for relevant question versions | Immutable; withheld until permitted release |
| MarkingRuleVersion | Scoring rules, marks, penalties, supported question types and precision/rounding | Immutable and pinned to TestVersion |
| Attempt | Learner, test snapshot, state, server timestamps, deadline and idempotency identity | Constrained state transitions; terminal state cannot reopen |
| AttemptItem | Ordered snapshot of a QuestionVersion and scoring references | Immutable for attempt lifetime |
| Answer | Attempt item, canonical response, revision, save time and mutation identity | Mutable only while eligible; revisions auditable |
| Result | Attempt, immutable scoring snapshot, totals and release state | Created once; corrections require a separately audited process |

### 4.1 Required attempt snapshot

At creation, capture TestVersion; ordered AttemptItems and exact QuestionVersions; server-held AnswerKeyVersion references; MarkingRuleVersion and parameters; and any content/asset version identifiers needed to reproduce learner-visible questions. Never resolve attempt content through a mutable “latest version” pointer after start.

### 4.2 Integrity constraints

- One Attempt belongs to exactly one authenticated learner and one TestVersion.
- Each AttemptItem identifies one ordered question snapshot within that attempt.
- Each Answer belongs to one AttemptItem; at most one current revision exists for that item.
- At most one final Result exists per terminal attempt under the configured result policy.
- A Result references the exact Attempt and scoring snapshot that produced it.
- Referential deletion must not destroy evidence needed to reproduce a historical result; retention/deletion is an owner/legal decision.
- Client-supplied score, answer key, marks, deadline and entitlement state are never authoritative.

## 5. Attempt state machine

| State | Meaning | Permitted next state |
|---|---|---|
| IN_PROGRESS | Open; eligible answer saves may be accepted | SUBMITTED or EXPIRED |
| SUBMITTED | Submission accepted and result finalised | None |
| EXPIRED | Server expiry policy closed/finalised the attempt | None |

A start command creates IN_PROGRESS; loading/offline states belong to the client UI, not the authoritative attempt.

Transition rules:
1. A valid start creates one attempt with server-generated identity, start time and deadline if timed.
2. Resume returns the same eligible IN_PROGRESS attempt and acknowledged answers. It never resets start time or deadline.
3. Save is accepted only while IN_PROGRESS and before the server-enforced deadline.
4. Submit atomically closes the attempt, freezes accepted answers and creates or retrieves its single result.
5. The server enforces expiry even if the client is closed/offline. Client clocks are display aids only.
6. SUBMITTED and EXPIRED attempts reject answer mutations and cannot be reopened by retrying start/save/submit.
7. Refresh, reconnect or app restart cannot discard acknowledged answers or create a replacement attempt.

Attempt limits, retake behavior and exact expiry policy must be approved before a saleable test is configured. This contract does not choose whether an expired attempt is auto-finalised, left unscored or handled otherwise.

## 6. Protocol-neutral operation semantics

These operations may later map to REST, GraphQL, RPC or another approved interface without changing their meaning.

### 6.1 Browse package/test

Return only published/visible catalogue metadata. Before presenting a test as launchable, the service checks authenticated learner access and test publication/window state. Hiding a purchase control is not access control. The synthetic slice uses a seeded grant and no payment provider.

### 6.2 Start or resume

**Inputs:** authenticated principal derived by the service, TestVersion identity and client-generated idempotency key.

**Success:** Attempt identity/state, server start timestamp, server deadline or explicit untimed state, snapshot identity, ordered learner-visible questions and acknowledged answer revisions.

- Same key and same semantic payload returns the original outcome.
- If policy permits and an eligible attempt already exists for this learner/test, resume it instead of creating a duplicate.
- Reusing a key with a different semantic payload is a conflict.
- Check attempt limits, test windows, access validity and publication state.
- Never include correct answers or unreleased explanations in learner payloads.

### 6.3 Save answer

**Inputs:** Attempt and AttemptItem identities, question-type-conforming answer payload, expected current answer revision and client-generated mutation/idempotency key.

**Success:** Canonical accepted answer, new revision, server acknowledgement timestamp and attempt state.

- Validate ownership, state, deadline, item membership and answer shape.
- Acknowledge only after durable acceptance by the authoritative store.
- Retry with same key and identical payload returns the original acknowledgement, not a second revision.
- Same key with a different payload is a conflict.
- Expected revision prevents delayed writes silently overwriting newer answers; stale revision returns a conflict and current revision information.
- Distinguish unacknowledged local edits from server-acknowledged answers.
- A save racing with submit is serialised by the authoritative service: a save committed before the terminal transition is included; one after it is rejected.

The technical owner must map this optimistic-concurrency contract to an atomic persistence operation in the selected stack.

### 6.4 Submit

**Inputs:** Attempt identity and client-generated idempotency key. The client sends no score, answer key, trusted duration or trusted submission timestamp.

**Success:** terminal attempt state, Result identity, server finalisation timestamp and permitted result summary.

- Submission is one atomic state transition plus one result creation/retrieval operation.
- Repeated submit with the same key/payload returns the same result.
- Lost responses and concurrent submit commands cannot create multiple results or score twice.
- Once submission wins, later answer saves fail with a stable terminal-state error.
- If the deadline passed, the configured expiry policy wins; a client cannot extend an attempt with a forged timestamp.
- A failure before commit leaves the attempt recoverable; no half-finalised result is exposed.

### 6.5 Retrieve result

Verify learner ownership and configured result visibility/release policy. Return the immutable result snapshot; never recalculate from current question content or current marking rules. Explanation/answer-key release timing remains a product decision.

## 7. Deterministic scoring

Scoring runs server-side from accepted Answer revisions frozen at finalisation, captured AnswerKeyVersion references, captured MarkingRuleVersion and the exact question-type evaluator version. Never score from mutable current questions, client totals or client clocks.

For a test explicitly configured for single-correct MCQ:
- Correct response earns configured positive marks.
- Incorrect response receives the configured non-negative penalty.
- Unanswered response receives the configured unanswered award.

The sum is the raw score before any explicitly configured score floor, scaling or display rounding. Those policies belong in the immutable MarkingRuleVersion; they are not inferred by a client. Partial credit, multiple-correct, numeric tolerance and subjective types need their own reviewed deterministic evaluator and independent fixtures.

Minimum Result fields: Result/Attempt identities; TestVersion and marking-rule version; correct/incorrect/unanswered counts; raw and maximum score; accuracy only when denominator/rounding are defined; server-calculated elapsed time; finalisation timestamp and release state.

Owner decisions remain open for score floor, precision/rounding, accuracy denominator and expiry scoring. Test fixtures must state their parameters explicitly and must not imply a universal KVR marking policy.

## 8. Error and recovery semantics

| Category | Meaning | Required client behavior |
|---|---|---|
| UNAUTHENTICATED | No valid principal | Request sign-in; do not blindly retry mutation |
| ACCESS_DENIED | Learner lacks resource access | Show access state; do not infer payment outcome |
| RESOURCE_UNAVAILABLE | Unpublished, outside window or unavailable | Refresh catalogue/status |
| ATTEMPT_LIMIT_REACHED | No further attempt allowed | Show policy outcome |
| ATTEMPT_NOT_FOUND / NOT_OWNED | Absent or belongs to another learner | Do not disclose another learner's data |
| ATTEMPT_TERMINAL | Submitted or expired | Retrieve terminal state/result |
| DEADLINE_PASSED | Server deadline prevents mutation | Retrieve authoritative state |
| VALIDATION_FAILED | Invalid command/answer shape | Preserve local draft; show field correction |
| REVISION_CONFLICT | Expected answer revision is stale | Fetch and explicitly reconcile |
| IDEMPOTENCY_CONFLICT | Same key reused with different payload | Stop automatic retry; report client defect |
| TEMPORARY_FAILURE | Commit outcome cannot be confirmed | Retry exact command with same key and payload |

The client distinguishes “not acknowledged” from “rejected”. An uncertain network outcome is retried with the same idempotency key and payload, never a newly generated key.

## 9. Security, privacy and accessibility

- Derive learner identity from a verified session/token; never trust a client-supplied learner ID.
- Authorise every package, test, attempt, answer and result operation server-side.
- Do not expose answer keys, unreleased explanations, other learners' attempts or internal scoring metadata.
- Validate payloads against the exact question type and published version; bound/rate-limit mutations according to the eventual threat model.
- Record security-relevant transitions without logging passwords, tokens or unnecessary answer content.
- Use synthetic data only. Privacy retention, deletion, export and lawful-basis requirements remain open before real learner data.
- Support keyboard/assistive-technology question navigation, explicit saved/pending/error states, sufficient contrast and non-colour-only cues.
- Preserve learner-selected language and Telugu shaping; never auto-select language from location/device.
- ASVS 5.0.0 Level 2 with risk-based Level 3 elevations remains proposed until product/security owner ratification. No compliance claim is made.

## 10. Acceptance and verification matrix

These are specifications, not executed tests. Expected values must come from independent synthetic fixtures, not from the implementation under test.

| ID | Scenario | Required outcome |
|---|---|---|
| AT-001 | Browse published synthetic package | Only published/visible items returned |
| AT-002 | Browse hidden/unpublished test | Not launchable or exposed as published |
| AT-003 | Start with synthetic access grant | One IN_PROGRESS attempt and immutable snapshot |
| AT-004 | Start without access grant | ACCESS_DENIED; no attempt |
| AT-005 | Repeat start with same key | Same attempt; no duplicate |
| AT-006 | Resume after refresh/restart | Same attempt, deadline and acknowledged answers |
| AT-007 | Attempt limit reached | ATTEMPT_LIMIT_REACHED; no extra attempt |
| AT-008 | Test window closed | RESOURCE_UNAVAILABLE; no attempt |
| AT-009 | Save valid answer | Durable acknowledgement and incremented revision |
| AT-010 | Retry save after lost response | Same acknowledgement; no duplicate revision |
| AT-011 | Reuse save key with different payload | IDEMPOTENCY_CONFLICT; answer unchanged |
| AT-012 | Submit stale answer revision | REVISION_CONFLICT; newer answer preserved |
| AT-013 | Malformed answer payload | VALIDATION_FAILED; stored answer unchanged |
| AT-014 | Mutate another learner's attempt | No disclosure or mutation |
| AT-015 | Save after terminal state | ATTEMPT_TERMINAL; answer unchanged |
| AT-016 | Submit valid attempt | One terminal transition and one immutable result |
| AT-017 | Retry submit after lost response | Same Result identity and score |
| AT-018 | Concurrent submit from two clients | One terminal state and one Result |
| AT-019 | Save races with submit | Deterministic ordering; only accepted pre-transition save included |
| AT-020 | Submit after deadline | Configured expiry policy enforced using server time |
| AT-021 | Change client clock | No effect on authoritative deadline/elapsed time |
| AT-022 | Change question/answer key after start | Existing attempt/result use captured versions |
| AT-023 | Change marking rule after start | Existing attempt uses captured rule |
| AT-024 | Score correct/incorrect/unanswered fixture | Exact awards match independent oracle |
| AT-025 | Another learner retrieves result | No result disclosure |
| AT-026 | Failure before final commit | Attempt recoverable; retry does not double-finalise |
| AT-027 | Commit succeeds but response is lost | Same key retrieves committed outcome |
| AT-028 | Web and Android run same fixture | Equivalent server state/result semantics |

At minimum, the independent scoring fixture contains one correct, one incorrect and one unanswered response with hand-calculated per-question awards and total. Include zero-penalty, negative-raw-score, optional floor, decimal-mark and rounding boundaries as applicable. No universal floor or rounding rule is implied.

Fault tests must cover accepted-but-response-lost, not-committed-and-response-lost, duplicate and concurrent clients, app restart, network loss before/after acknowledgement, deadline crossing during save/submit, and content/rule changes after attempt creation. A UI-only demo or mocked local score does not satisfy these criteria.

## 11. Owner decisions required before implementation is frozen

| Decision | Required owner outcome | Status |
|---|---|---|
| First exam stream/package | Name first launch stream and content-readiness boundary | OPEN |
| Initial question types | Confirm single-correct MCQ-only slice or explicit alternative | OPEN |
| Attempt policy | Attempts per learner, resume and retake behavior | OPEN |
| Timing | Timed/untimed practice, duration and deadline boundary | OPEN |
| Expiry | Auto-finalise saved answers, leave unscored or other policy | OPEN |
| Marking | Positive/negative marks, floor, precision and rounding | OPEN |
| Accuracy | Denominator and display rounding | OPEN |
| Result release | When score, correct answers and explanations become visible | OPEN |
| Access | Synthetic grant for proof; production entitlement rules separate | SYNTHETIC ONLY |
| Language/content | First ready content set; learner chooses language | OPEN |
| Accessibility | Ratify WCAG 2.2 AA target and device/test coverage | PROPOSED |
| Security | Ratify ASVS 5.0.0 level and risk profile | PROPOSED |
| Data retention/deletion | Approve privacy/legal policy before real learner data | OPEN |

Technical owners separately approve the physical data model, API protocol, persistence transaction design, authentication/session mechanism, test toolchain and deployment environment. This contract intentionally does not decide them.

## 12. Implementation sequence after review

1. Ratify product decisions in §11 that affect the first test.
2. Approve the logical model and physical persistence design; record consequential architecture choices in an ADR.
3. Implement server-side catalogue/access and synthetic test seeding.
4. Implement start/resume and immutable snapshots.
5. Implement answer save with durable acknowledgement, idempotency and concurrency control.
6. Implement atomic submit/expiry and server scoring against independent fixtures.
7. Implement one thin learner web journey against the shared service.
8. Verify identical service semantics with Android before claiming platform parity.
9. Add operations, security, accessibility, backup/recovery and release evidence before production launch.

Freeze shared semantics before parallel web/Android implementation.

## 13. Completion boundary

This document is complete as a proposed contract only. It does not close S0, D-01, T5 or T6. It authorises no dependency installation, JSON Schema validation, renderer execution, CI change, build, deployment or production-data use.

Acceptance requires explicit product-owner review of §11 and technical-owner review of the contract and implementation mapping. Implementation acceptance requires the test matrix and evidence tied to exact source commits and artifacts.
