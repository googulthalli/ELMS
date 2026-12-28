# KVR Studies — MVP 0 Practice Attempt Contract Addendum

**Document ID:** KVR-CONTRACT-ATTEMPT-001-A  
**Version:** 1.1 addendum to proposed contract v1.0  
**Date:** 2026-12-28 UTC  
**Status:** DRAFT · TECHNOLOGY-NEUTRAL · OWNER / TECHNICAL REVIEW REQUIRED  
**Parent:** [MVP 0 Practice Attempt Contract v1.0](./KVR_MVP0_PRACTICE_ATTEMPT_CONTRACT_v1.0.md)  
**Repository:** googulthalli/ELMS

## 1. Authority and purpose

This addendum is part of the proposed practice-attempt contract. It resolves technical ambiguities discovered by checking the v1.0 draft against the current KVR owner-direction document, requirements traceability matrix, educational-content contract, P0 fixture plan and primary technical standards.

Where this addendum is more specific than, or conflicts with, v1.0, this addendum is the proposed controlling text for review. It does not approve unresolved product policy, a framework, database, API protocol, runtime, dependency, payment provider, deployment or production data use.

## 2. Repository and product-source reconciliation

The owner direction describes one owner-operated KVR Studies academy, delivered through one website and one Android learner application backed by shared authoritative services. It explicitly rejects a default multi-academy SaaS model and leaves first exam stream, paid package, purchase policy and platform choices open.

The requirements traceability matrix identifies the test engine as P0 and specifically calls for server clock, autosave, resume, idempotent submission, immutable attempt snapshots and fault-injection acceptance. The educational-content contract requires versioned canonical content, immutable published question versions, provenance and typed question/visual content. The P0 fixture README is authoring-only and explicitly NOT EXECUTED; it does not prove renderer readiness or authorize T6 Phase B.

Consequences for this contract:

- Keep the first journey synthetic and limited to one published package/test.
- Use one shared server-side authority for both clients.
- Pin immutable test, question, answer-key, marking-rule and evaluator identities into the attempt.
- Do not expand this attempt contract into commerce, payment-provider integration, content-editor implementation or renderer execution.
- Do not treat any candidate stack/toolchain proposal as an approved technology decision.

## 3. Start/resume concurrency is separate from request idempotency

A request idempotency key prevents the same logical command from executing twice. It does not prevent two devices from issuing two distinct start commands with two different keys.

The product owner must choose the active-attempt policy before implementation is frozen. The policy must define its uniqueness scope, such as one active attempt per learner and test version, or multiple explicit attempt slots. This addendum does not choose between those business rules.

The service must enforce the selected scope atomically with attempt creation:

1. Authenticate the learner from the verified session; never accept a client-supplied learner identity as authority.
2. Resolve the published TestVersion and access grant.
3. Determine the policy-defined attempt slot/scope.
4. Serialize the create-or-resume decision for that learner and scope.
5. Create at most the number of active attempts allowed by the policy, or return the already eligible attempt for resume.
6. Persist the attempt and start-command idempotency outcome as one logical atomic operation.

A client-side “check for active attempt, then create” is not sufficient. Two concurrent requests can both observe no active attempt. A database uniqueness constraint, serializable transaction, compare-and-swap or another implementation-specific primitive may be selected later; the contract requires the invariant, not a particular storage product.

## 4. Idempotency contract for start, save and submit

RFC 9110 defines idempotent method semantics and advises against automatically retrying non-idempotent requests unless the application provides a safe way to know that the operation can be repeated. The KVR service therefore needs an explicit application-level idempotency contract regardless of whether the eventual transport uses POST, PUT, GraphQL or RPC.

### 4.1 Key scope and request identity

Each idempotency record is scoped by:

- authenticated principal;
- operation name and contract version;
- relevant resource scope (test/version for start; attempt and item for save; attempt for submit);
- client-generated idempotency key.

The key is not an authentication credential, authorization grant or substitute for object-level access checks.

Bind the key to a deterministic, versioned canonical fingerprint of the semantic request. Same scope/key and same fingerprint is a retry. Same scope/key and a different fingerprint returns IDEMPOTENCY_CONFLICT and must not execute. Canonicalization rules must be stable and tested; transport-only fields must not change the semantic fingerprint.

### 4.2 Duplicate and in-progress behavior

- The first request claims the key and executes the command at most once.
- A concurrent duplicate with the same key/fingerprint must either wait for the first outcome or return OPERATION_IN_PROGRESS with a safe retry/poll instruction. It must not execute the mutation again.
- A completed retry returns a semantically equivalent outcome, including the same attempt/result identity and answer revision. Volatile transport headers need not be identical.
- A duplicate with a different fingerprint returns IDEMPOTENCY_CONFLICT.
- An uncertain client outcome is retried with the exact same key and semantic payload. The client must not generate a new key merely because the response was lost.

### 4.3 Atomicity and retention

The idempotency record, mutation and replayable outcome form one logical atomic commit. A crash must not leave a committed answer/attempt/result without a resolvable idempotency outcome, or a completed idempotency record for a mutation that never committed.

Retain the key while its attempt is active and throughout the configured post-terminal retry/recovery window. Exact duration, storage bounds, cleanup and key entropy are technical-owner decisions. Cleanup must never allow an active command to execute again. Raw keys and answer content must not be written to general logs.

### 4.4 Operation-specific invariants

- **Start:** identical retries return the same attempt. Distinct keys still pass through the active-attempt policy in §3.
- **Save:** answer mutation, revision increment and idempotency outcome commit atomically. A retry returns the same acknowledged revision; it does not create another revision.
- **Submit:** the terminal transition, frozen answer set, scoring outcome and Result identity are committed atomically for this small synchronous MVP 0 slice. If the selected implementation cannot make this atomic, the architecture must introduce an explicit durable finalization state and recovery protocol before coding; it may not expose a half-finalized result.

## 5. Answer concurrency and save acknowledgement

Every accepted answer mutation uses an expected current revision. The authoritative service performs a compare-and-swap equivalent:

- If expected revision equals the current revision, validate and persist the canonical answer and increment the revision.
- If it does not match, return REVISION_CONFLICT and the current revision metadata permitted to that learner.
- Two clients writing the same expected revision cannot both become the current revision.
- The answer write, new revision and idempotency outcome are atomic.
- A save acknowledgement is sent only after durable acceptance. “Queued locally”, “sent” and “server acknowledged” are distinct client states.
- A delayed save that loses the race with submission is rejected; it must not mutate a terminal attempt.

The implementation must preserve the accepted answer revision history needed to explain the final result, without retaining unnecessary sensitive data indefinitely.

## 6. Time authority and expiry arbitration

- Persist authoritative times as UTC instants. Localized display must not change the stored instant.
- Timed and untimed modes are explicit, versioned test-policy values. An absent deadline is not silently interpreted as untimed.
- A timed attempt has a server-created start instant and immutable deadline.
- The deadline is exclusive: a mutation is eligible only if its authoritative per-attempt decision/serialization point is strictly earlier than the deadline. At or after the deadline, the deadline wins.
- Start/resume, save, submit and expiry are serialized against the same attempt. Client clock, request arrival time and local countdown do not decide the winner.
- Expiry must not depend solely on a background job running at the exact deadline. A command/read that encounters an overdue active attempt must establish or return the authoritative expired state according to policy.
- EXPIRED is terminal. Expiry does not, by itself, imply that a Result is scored, created or released. Those remain separate owner decisions.
- If a timed activity permits pauses or accommodations, their effect on deadline and elapsed duration must be explicit in the immutable policy version.

For implementation, define one authoritative decision point that can be tested under concurrent save/submit/expiry. Do not mix application-host clocks or accept client timestamps as evidence.

## 7. Deterministic scoring corrections

The v1.0 wording “non-negative penalty” is clarified: the penalty is a magnitude greater than or equal to zero that is subtracted from the configured award. It is not a negative value that a client may reinterpret.

- The raw score may be negative unless the immutable MarkingRuleVersion explicitly defines a floor.
- The rule version declares score unit/scale, precision, rounding mode, rounding stage and the order of any floor/scaling/display operations.
- Authoritative arithmetic uses exact decimal or integer-scaled units; binary floating-point is not the scoring authority.
- Correct, incorrect, unanswered and any partial-credit outcomes are disjoint and defined per evaluator.
- Each attempt pins the evaluator identifier/version as well as the MarkingRuleVersion. A later evaluator deployment must not silently change historical results.
- A Result records enough provenance to reproduce the calculation: frozen question identities, accepted answer revisions, rule parameters, evaluator version, per-item outcome/award and aggregate totals.
- Accuracy is not a universal field until its denominator and rounding policy are defined.
- Elapsed duration is derived from authoritative server instants. Pause/accommodation semantics, if any, must be part of the test policy.

The owner still decides score floor, marks, penalty values, precision, rounding, accuracy denominator, first-slice question types and expiry scoring. The example acceptance fixtures must use explicitly stated synthetic parameters and an independently hand-calculated oracle.

## 8. Security and abuse-resistance requirements

Add these controls to the v1.0 trust-boundary section:

- Perform object-level authorization for every operation that resolves a package, test, attempt, answer, item or result identifier. Checking only that a supplied learner ID matches the session is insufficient.
- Re-check resource ownership/access for every read and mutation; never assume that an unguessable identifier replaces authorization.
- Idempotency keys do not authorize access and must not bypass the normal authorization check on a replay.
- Enforce maximum request/answer sizes, operation-specific rate limits, execution timeouts and bounded list/page sizes. Set numeric limits from the threat model and capacity evidence before production.
- Rate-limit repeated start/save/submit and other sensitive business flows without losing legitimate retry semantics.
- Avoid logging raw idempotency keys, authentication tokens, answer keys or unnecessary learner answer content.
- Use synthetic data only in this slice. Real learner retention, deletion, export, lawful basis and support access require a separate privacy/legal decision.

These requirements address OWASP API Security Top 10 2023 API1 (Broken Object Level Authorization) and API4 (Unrestricted Resource Consumption); they are not a claim that KVR is secure or compliant.

## 9. Accessibility requirements for timed and saved states

WCAG 2.2 SC 2.2.1 (Level A) requires a time limit to be turn-off-able, adjustable, extendable with the specified warning/extension mechanism, or covered by a defined exception. A mock test is not automatically exempt merely because it resembles an exam. For each timed activity, record why timing is essential to the activity or provide an applicable adjustment/extension route. Untimed practice and reasonable accommodations must be considered in the product policy.

WCAG 2.2 SC 4.1.3 requires status messages to be programmatically determinable without receiving focus. For the exam player, pending, saved, save-failed, submitted and result-ready states must be exposed to assistive technology without unnecessary focus movement. The learner must not rely on colour alone to understand saved/error/submitted state.

WCAG 2.2 AA remains a proposed product target pending owner ratification. This addendum does not claim conformance.

## 10. Additional acceptance scenarios

Retain AT-001 through AT-028 in the parent contract and add:

| ID | Scenario | Required outcome |
|---|---|---|
| AT-029 | Two distinct start keys concurrently target one policy-defined active-attempt scope | The selected attempt policy is enforced atomically; no excess active attempt |
| AT-030 | Two identical requests with the same key arrive concurrently | One mutation; duplicate receives the same outcome or OPERATION_IN_PROGRESS |
| AT-031 | Same idempotency key is reused with a different canonical payload | IDEMPOTENCY_CONFLICT; no second mutation |
| AT-032 | Process fails around the mutation/idempotency commit | Both mutation and replay record commit, or neither does |
| AT-033 | Active attempt crosses idempotency cleanup boundary | Key remains available; command cannot execute again |
| AT-034 | Save/submit arrives exactly at or after deadline | Exclusive deadline rule is enforced at the authoritative decision point |
| AT-035 | Save, submit and expiry race on one attempt | One serialized order; no post-terminal mutation or duplicate result |
| AT-036 | Two clients save against the same expected revision | One wins; the stale writer receives REVISION_CONFLICT |
| AT-037 | Scoring crosses decimal, negative-total, floor and rounding boundaries | Exact result matches independent oracle and versioned rule order |
| AT-038 | Evaluator implementation changes after attempt creation | Historical attempt retains pinned evaluator semantics or fails closed if unavailable |
| AT-039 | Timed mode is evaluated against WCAG 2.2 SC 2.2.1 | Applicable mechanism is present or activity-specific exception is documented and reviewed |
| AT-040 | Save/pending/error state changes | Status is programmatically exposed and understandable without colour |
| AT-041 | Learner substitutes another learner's attempt/item/result identifier | Object-level authorization denies access without disclosure or mutation |
| AT-042 | Oversized answer or abusive start/save traffic is submitted | Configured size and operation limits are enforced without corrupting attempt state |

## 11. Owner and technical-owner decisions added

| Decision | Required outcome | Owner |
|---|---|---|
| Active-attempt concurrency | One active attempt or explicit concurrent slots; define uniqueness scope | Product owner |
| Expiry result policy | Whether saved answers are scored, whether a Result is created and when it is released | Product owner |
| Timing/accommodations | Timed versus untimed modes, pause/extension/accommodation policy and SC 2.2.1 rationale | Product + accessibility owner |
| Scoring representation | Mark scale/precision, penalty semantics, negative-score floor, rounding stage/mode and accuracy denominator | Product owner |
| Idempotency contract | Key scope, canonical fingerprint, in-progress behavior, retention/recovery window and bounded storage | Technical owner; product policy input |
| Transaction/recovery mapping | Atomic persistence and crash-recovery design for start/save/submit | Technical owner |
| Evaluator lifecycle | Version pinning, compatibility and retention of evaluator implementations | Technical owner + assessment/content owner |
| Privacy retention | Retention/deletion/export policy before real learner data | Product/legal owner |

## 12. Implementation and verification order

1. Ratify product decisions that determine the first test and attempt policy.
2. Approve the logical model and the active-attempt uniqueness rule.
3. Select the implementation stack only through the repository's separate architecture and dependency gates.
4. Map atomic idempotency, answer revision compare-and-swap and per-attempt serialization to the chosen persistence mechanism; document the mapping in an ADR.
5. Build an independent synthetic scoring oracle before implementing the scorer.
6. Implement the server contract and test AT-001…AT-042, including fault injection and concurrency.
7. Implement one thin web learner journey against the shared service.
8. Verify Android against the same service and fixtures; do not claim parity from mocked client behavior.
9. Complete security, accessibility, operations, backup/recovery and release evidence before production use.

## 13. Primary sources checked

Verified 2026-12-28 UTC. These are normative or primary technical references, not implementation-stack endorsements.

- IETF, [RFC 9110 — HTTP Semantics, §9.2.2 Idempotent Methods](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2). Defines idempotent effects and cautions against automatic retry of non-idempotent requests without an application-level safety mechanism.
- Amazon Builders' Library, [Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/). Describes caller-scoped request identifiers and atomic coupling between idempotency recording and associated mutations. Used as a design reference only; AWS is not selected as a provider.
- OWASP API Security Top 10 2023, [API1 Broken Object Level Authorization](https://api-security.owasp.org/editions/2023/en/0xa1-broken-object-level-authorization/). Requires object-level authorization for each operation acting on client-supplied object identifiers.
- OWASP API Security Top 10 2023, [API4 Unrestricted Resource Consumption](https://api-security.owasp.org/editions/2023/en/0xa4-unrestricted-resource-consumption/). Identifies bounded payloads, request rates, timeouts and resource consumption as API controls.
- W3C, [Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/), especially SC 2.2.1 Timing Adjustable and SC 4.1.3 Status Messages. Provides technology-neutral, testable accessibility requirements.
- OWASP, [Application Security Verification Standard 5.0.0](https://asvs.owasp.org/). Current stable application-security verification standard; KVR's target level remains proposed pending owner ratification.

Implementation must re-check current versions and applicability when the stack and release target are selected.

## 14. Verification boundary

This addendum is a specification change only. No application code, schema validator, dependency, build, test, renderer, CI workflow, cloud resource, production data or deployment was changed or executed. The acceptance scenarios are required future tests, not passed tests. T5 remains NOT COMPLETE; T6 Phase B remains authorization-gated.
