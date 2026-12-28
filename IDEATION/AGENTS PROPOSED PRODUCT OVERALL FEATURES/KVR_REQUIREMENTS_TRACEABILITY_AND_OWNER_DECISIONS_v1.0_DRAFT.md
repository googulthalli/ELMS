# KVR Studies — Requirements Traceability and Owner Review Matrix

**Version:** 1.0  
**Date:** date unverified  
**Status:** DRAFT · OWNER REVIEW REQUIRED · NOT AN IMPLEMENTATION AUTHORIZATION  
**Branch:** research/learnyst-competitor-product-features-2026-12-27  
**Companion:** local KVR_COMPLETE_PRODUCT_AND_ENGINEERING_REQUIREMENTS_SYNTHESIS_v1.0_DRAFT.md (26 domains; intentionally not committed pending owner review)

## Purpose and reading rules

This matrix is the review entry point for the 26-domain synthesis. It maps each domain to existing ELMS source documents, distinguishes existing requirements from gaps, and preserves unresolved authority conflicts. It is not a replacement for the linked contracts and does not silently resolve owner decisions.

**Source precedence:** (1) owner direction / MVP 0; (2) current KVR product proposal; (3) older MVP 01 scope only where non-conflicting; (4) competitor research as evidence, not a feature mandate; (5) normative math/visual/LLM/rendering contracts in their domains; (6) T5/T6 evidence and issue gates; (7) stack and requirements drafts as proposals.

Priority labels: **P0** first-revenue essential; **P1** post-launch expansion; **P2** conditional scale investment; **GATE** decision/evidence required before a downstream activity. These are planning labels, not authorisation to implement.

## Owner-change provenance — PR #2

The product proposal's standalone subject-package and optional flat Mega Bundle rules include an owner-merged change: [PR #2](https://github.com/googulthalli/ELMS/pull/2), merged into this research branch at **2026-12-27T18:29:43Z**, merge commit `2508a8940a1686fd7d12e1f4a818858cac2cd68f`. This is the controlling source for the package/bundle clarification. The requirements in Domain 1 and Domain 13 and conflict C-04 reflect that change; it does not resolve other owner decisions.



## D-01 repository-purpose resolution — owner-merged PR #9

The owner confirmed that `googulthalli/ELMS` is the canonical engineering repository for the KVR Studies web and Android applications. PR #9 merged at `2026-12-28T00:36:23Z`, with merge commit `f37035f65bb99df96fcf5224f7084278cc1cdb03`. The repository-identity portion of D-01 is RESOLVED. Issue #5 now tracks only the remaining S0 technical implementation baseline inside ELMS. Do not ask for a second repository or imply that creating one is still a pending choice. Runtime/framework/package-manager decisions remain separate and unapproved until recorded and accepted.

## 1. Twenty-six-domain source traceability

| # | Requirement domain | Existing ELMS sources | Coverage and remaining work | Proposed band / gate |
|---:|---|---|---|---|
| 1 | Product strategy and commercial scope | Owner Direction §§1–5; Product Proposal §§1–3, 5–6; Competitor Matrix §5 | Strong direction: single owner-operated academy, AP/TS competitive exams, first 1–3 saleable streams. Owner must freeze streams, price, validity, refund policy and first-revenue measures. | P0 + owner scope freeze |
| 2 | User research, personas and journeys | Owner Direction §4; Product Proposal §3 and §4; older MVP 01 role descriptions | Roles and intended journeys are described. No validated learner interviews/usability research or measured task baselines are evidenced. | P0 discovery gap |
| 3 | UX/UI design system and interaction design | Product Proposal §§4.2, 4.4, 4.13; Owner Direction §§5.1–5.2; Visual Markup Contract; Competitor Matrix §§3, 5 | Workflow requirements exist, especially import editor and exam player. Missing full IA, screen inventory, design tokens, wireframes, prototypes, responsive specs, component/state library and usability acceptance evidence. | P0 design workstream |
| 4 | Public website and learner web app | Owner Direction §5.1; Product Proposal §§4.1, 4.8–4.15; older MVP 01 | Home/catalogue/product pages, search, account, dashboard, orders, tests, results, PDFs, support and SEO are specified. Page-level acceptance, navigation and edge-state designs remain to be produced. | P0 |
| 5 | Android learner application | Owner Direction §5.2; Product Proposal §§4.13, 4.15; official Play policy links in Owner Direction | Shared-backend learner app is directed; native framework, API/device matrix, app signing, store release, update/rollback, notification and purchase policy are unresolved. | P0 surface; platform GATE |
| 6 | Identity, authentication and authorization | Owner Direction §4.2; Product Proposal §§4.1, 4.9, 4.14; older MVP 01 §§2, 21 | Secure learner identity and scoped staff roles required. Enterprise SAML/SCIM is not MVP 0 by default; MFA, session policy, role × action × resource matrix and recovery acceptance need detail. | P0 core auth; SAML/SCIM P1/P2 |
| 7 | Question bank and content governance | Owner Direction §5.3; Product Proposal §4.2; Competitor Matrix §§2–3; older MVP 01 | Reusable question bank, taxonomy, immutable versions, review lifecycle, provenance and question health are specified. Canonical schema and first-exam question types must be frozen. | P0 |
| 8 | Import pipeline and editorial workspace | Owner Direction §5.3; Product Proposal §4.2 and import workflow; Competitor Matrix §3.1; older MVP 01 | XLSX/CSV P0 with safe parsing, source preservation, sanitisation, row diagnostics, correction, re-verification and idempotent commit. DOCX/PDF/OCR/AI extraction remain staged. | XLSX/CSV P0; advanced import P1/P2 |
| 9 | Math, visual markup and publishing/render pipeline | Math Equation Content Contract; Educational Content and Visual Markup Contract; External LLM Authoring Prompt Module; Zero-Budget Rendering Strategy; T5 register; T6 fixtures/README | Strong source contracts and six authored fixtures. KVR SVG renderer implementation is absent; fonts/licences, npm integrity, transitive dependencies and runtime remain open. No renderer execution evidence exists. | P0 capability; T5/T6 GATE |
| 10 | Test design, exam templates and delivery engine | Product Proposal §§4.3–4.4; older MVP 01 §3; Competitor Matrix §§2–3.1 | Exam-specific rules, palette states, server clock, autosave, resume, idempotent submit and immutable attempt snapshots specified. Need full attempt state machine and fault-injection acceptance. | P0 |
| 11 | Test series, scheduling and progression | Owner Direction §§5.1, 5.3; Product Proposal §4.5; older MVP 01 §§1–2 | Series → Set → Test, availability and releases are specified. Content-release time, test window, attempt limits and entitlement expiry must remain distinct. | P0 |
| 12 | Results, analytics and revision | Product Proposal §§4.6–4.7; Competitor Matrix §5; older MVP 01 | Candidate results, item/section/topic insights, bookmarks and revision basics specified. Percentile/ranking must respect cohort size and privacy. | P0 basic; advanced P1/P2 |
| 13 | Commerce, payment, refund and entitlement | Owner Direction §§1, 4–5; Product Proposal §4.8; Competitor Matrix §§2, 4–7; older MVP 01 | Free enrolment, one-time purchase, standalone products, coupons, optional flat bundle and server entitlements. Gateway, Android purchase policy, settlement/refund reconciliation and entitlement invariants require decisions. | P0 essentials; subscriptions/affiliate P1 |
| 14 | Learner operations, staff roles and dashboards | Product Proposal §§4.9–4.10; older MVP 01 §§19–20, 23–24 | Learner search/profile, scoped roles, exports and role-specific dashboards. Affiliate operations remain isolated and staged. | P0 minimal owner/content/commerce/support |
| 15 | Notifications and marketing permissions | Product Proposal §4.11; Competitor Matrix §§2–3; older MVP 01 §§20, 22 | Essential transactional messages P0. Promotional communication must be separated, purpose/channel-specific, revocable and subject to frequency controls. | P0 transactional; campaigns P1 |
| 16 | Customer support and service operations | Product Proposal §4.11; older MVP 01 §22; Owner Direction support entry points | In-app ticket + email support P0. Launch hours, response expectations, escalation and attachment handling require owner definition. | P0 |
| 17 | Accessibility, localisation and multilingual content | Product Proposal §4.13 and §8; Visual Markup Contract; Math Contract; T5 font register; older MVP 01 | Keyboard/screen-reader/contrast/responsive and Telugu shaping requirements exist in part. Define WCAG 2.2 AA target as a candidate, real-device shaping tests and learner-selected language behaviour. | P0 baseline; expanded AT matrix P1 |
| 18 | Security engineering and privacy governance | Product Proposal §4.14 and §8; older MVP 01 §§20–21; Owner Direction §5; official DPDP commencement reference in Competitor Matrix | Privacy-by-design, least privilege, server authorization, secure upload, rate limits, encryption, audit and recovery specified. Threat model, lawful basis, child handling and legal launch review remain. | P0 controls; legal GATE |
| 19 | Data architecture, schema and migrations | Product Proposal §7 and invariants; Math/Visual Contracts; issue #5 | Candidate domain model extensive but not a frozen canonical schema. Need one data dictionary, ERD, version/entitlement/payment invariants, migration/rollback and reconciliation contracts. | P0 design; app repo GATE |
| 20 | APIs, webhooks and external integrations | Product Proposal §4.15; Owner Direction §4.2; stack proposal; issue #5 | Payment/email adapters and documented events are candidates. Actual API boundary, webhook signature/idempotency and integrations depend on app source and provider decisions. | P0 minimal; APIs/SSO P1 |
| 21 | Testing and quality engineering | Product Proposal §8 and §10; T6 issue #4; fixtures README and six fixtures; synthesis §3.21 | Existing T6 fixtures are authored inputs, not passing tests. Need unit/integration/contract/E2E, browser/Android, rendering, security, accessibility, load, recovery and release acceptance evidence. | P0 quality gate; static JSON Schema check awaiting owner authorization |
| 22 | Developer experience and toolchain | Uploaded stack proposal; requirements-p0.txt; requirements-dev.txt; T5 register; agent-skills host compatibility docs | Python/Node/Android manifests and package managers are unselected. Node 20 must be withdrawn. Need reproducible locks, pinned toolchain policy, dev containers/local onboarding and non-overlapping lint/format rules. | GATE issue #5 |
| 23 | CI/CD, environments and release engineering | Product Proposal §10; release-operations, verification-loop and source-control-governance skills; PR #1 and issue gates | Release process should include verified checks, staging, artifact identity, owner acceptance, rollout/rollback and runbooks. No CI workflow changes are authorised; exact app CI is unknown. | GATE issue #5 + written CI authorization |
| 24 | Infrastructure, hosting, storage and cost controls | Zero-Budget Rendering Strategy; uploaded stack proposal; T5 register; issue #5 | Local/batch rendering and static assets are intended. Provider, region, database, object storage, backups, quotas, egress and billing safeguards remain unselected. | GATE issue #5 + cost review |
| 25 | Observability, SRE and incident response | Product Proposal §8; observability-incident-response skill; synthesis §3.25 | Need structured logs, metrics/traces, actionable alerting, incident runbooks, SLO, RPO/RTO, restore evidence and learner communication. Numerical targets must be set by owner from baseline. | P0 minimum; targets D-11 |
| 26 | Documentation, governance and change management | ELMS README/Agent Skills Guide; documentation-adr-maintenance and source-control-governance skills; issues #3/#4/#5; PR #1 | ADR, revision history, source traceability and PASS/FAIL/BLOCKED/NOT RUN discipline apply. Need one canonical requirement index, ownership, change request and deprecation policy for app phase. | P0 governance; owner review |

## 2. Conflicts and stale-reference register

| ID | Conflict / stale condition | Source evidence | Proposed handling (not a silent owner decision) |
|---|---|---|---|
| C-01 | Older MVP 01 describes broad LMS scope, while later owner direction sets one first-revenue academy. | Owner Direction §§1–4; Product Proposal §1 and immediate-scope precedence; older MVP 01 | Owner direction controls MVP 0. Keep older document as historical/reference where non-conflicting. |
| C-02 | Generic enterprise LMS requirements imply multi-tenant provisioning and white-label SaaS. | Owner Direction §4.1; Product Proposal §§2.2, 4.1, 11 | No multi-academy SaaS in MVP 0. Revisit only with a separate business case and decision. |
| C-03 | Older MVP 01 places SAML/OIDC/SCIM broadly at P0; current KVR proposal defers enterprise federation. | Product Proposal D-01, §§4.1/4.15, §5; older MVP 01 §21 | Consumer login and enterprise SSO are distinct. Keep SAML/SCIM deferred unless an institutional buyer requires them. |
| C-04 | Subject packages appear as P1 in the broad strategic table, but owner direction brings them into the first-revenue KVR scope. | Owner Direction §5 and companion precedence; Product Proposal §5 and D-18; owner-merged PR #2 (`2508a8940a1686fd7d12e1f4a818858cac2cd68f`, merged 2026-12-27T18:29:43Z) | Owner direction governs immediate MVP 0; each subject package remains independently purchasable; optional flat multi-subject Mega Bundle remains an additional one-level offer. |
| C-05 | Older language assumptions could auto-select by device/region. | Owner Direction §5.3; Product Proposal §4.13 | Learner explicitly selects language; never infer it from location or browser. |
| C-06 | NTA-specific navigation may be treated as universal exam behaviour. | Product Proposal D-07; older MVP 01 §3 | Exam template is the rule source; NTA is one template only. |
| C-07 | Older subscription/autopay requirements conflict with first-revenue simplicity. | Product Proposal D-04 and §5; Owner Direction §2.2 | One-time purchase/free enrolment first; autopay later unless owner confirms a validated need. |
| C-08 | Android digital purchase behaviour is not a simple web-checkout assumption. | Owner Direction §5.2 and official Play policy references | Recheck current Play policy before submission. Consumption-only is a candidate, not blanket permission for external checkout links. |
| C-09 | Stack proposal still mentions Node 20. | Uploaded stack proposal v1.0 and requirements-p0 comment | Withdraw Node 20. Node 26 is Active LTS access date unverified; Node 22/24 are Maintenance LTS. Commander 15 needs Node >=22.12.0. Actual selection waits for issue #5. |
| C-10 | PostgreSQL 16 was stated as preferred default despite PostgreSQL 19 now supported. | PostgreSQL official versioning page; stack proposal | No major pin. Compare provider, extensions, backup/upgrade tooling and supported minor versions. |
| C-11 | Redis was treated as a default free/open-source queue/cache. | Redis official licensing page; stack proposal | Conditional only. Redis 8 has AGPLv3/RSALv2/SSPLv1; establish need and selected distribution/licence. |
| C-12 | A candidate stack is mistaken for an implementation decision; older text also treats repository identity as open. | Owner-merged PR #9; Issue #5; ELMS tree audit; stack proposal | ELMS is the confirmed canonical repo. Issue #5 now tracks the S0 implementation/runtime baseline. No stack or lockfile is approved until technical decisions are evidenced and accepted. Prefer a modular-monolith-first evaluation and avoid speculative infrastructure. |
| C-13 | Authored fixtures are sometimes described as executed tests. | T6 issue #4; fixture README and manifest | Preserve Phase A authored status. Only report schema validation/renderer/smoke after actual authorized execution. |
| C-14 | Protected main and research branch contain different KVR corpus states. This row is a frozen historical snapshot; observation date unverified, not a live commit counter. | Snapshot: main @ `7bc6daee`; research branch @ parent `24ce7980` (66 ahead / 0 behind at that observation). The live verification procedure and current SHA must be recorded in ADR-0001 with an as-of UTC timestamp. | Report per-branch state; never reuse this historical count as current. Owner alone decides PR #1 integration. |
| C-15 | Earlier round-4 handoff reported GitHub App 403, but this session can read issues and PR and successfully post comments. | Live issue/PR fetches; comment IDs recorded in handoff | Mark access working in this session; do not repeat stale 403 diagnosis unless it recurs. |
| C-16 | KaTeX v0.19.4 was questioned by a lagging Releases-page search result. | Exact Git tag v0.19.4 package.json and CHANGELOG; npm listing | Exact source tag and changelog confirm v0.19.4 (2026-12-27). Keep npm archive dist.integrity and bundled font licences as open T5 gaps. |

## 3. Owner and technical-owner decision register

The following decisions are copied from the 26-domain synthesis and remain open. They are not resolved by this matrix.

| ID | Decision | Why it is needed | Gate / owner |
|---|---|---|---|
| D-01 | Canonical KVR app repository and default branch | Enables real stack discovery and implementation | **RESOLVED:** owner-merged PR #9 confirms ELMS at `f37035f65bb99df96fcf5224f7084278cc1cdb03`. Issue #5 remains open for S0 technical baseline, not repository identity. |
| D-02 | First 1–3 launch exam streams and supported question types | Bounds design, content and tests | Product scope freeze; owner |
| D-03 | First-release language(s) and bilingual requirements | Drives UI, fonts, content QA and testing | Product/design freeze; owner |
| D-04 | Website and Android implementation technologies | Determines platform tools and build/test strategy | After repo discovery; technical owner |
| D-05 | Python/Node versions, package managers and lockfile policy | Prevents EOL and non-reproducible builds | T5 + actual deployment target |
| D-06 | Payment provider and Android digital purchase policy | Controls checkout and entitlement design | Product/legal/commerce review |
| D-07 | Hosting, database, storage and backups | Controls cost, region, runtime and recovery | Infrastructure decision |
| D-08 | Redis/queue necessity and exact licence | Avoids unnecessary service and licence risk | Architecture + T5 |
| D-09 | Design system owner and design tool | Needed before UI implementation | UX workstream |
| D-10 | Test stack and release gates | Makes quality evidence measurable | QA/technical owner |
| D-11 | Initial SLO, RPO and RTO targets | Sets operational promise and recovery design | Owner after baseline |
| D-12 | Child/minor access policy | Determines applicable age and parental-consent handling | Product/legal review |
| D-13 | Privacy retention, export, deletion and lawful-basis mapping | Needed for real data processing | Legal/privacy review |
| D-14 | Launch support hours and response policy | Aligns learner promise with owner capacity | Owner |
| D-15 | Explicit Phase B authorisation | Permits environment setup and checks | Written owner approval |
| D-16 | Scope freeze and priority acceptance | Prevents scope drift | Owner |

## 4. Required review outcome

The owner should review:
1. The 26-domain synthesis (local draft) and this source/conflict matrix.
2. The C-01…C-16 handling proposals, especially first-release priorities and Android/payment rules.
3. D-01…D-16 and name the decision owner where the technical owner is different.
4. The exact MVP 0 acceptance boundary before the synthesis is committed as the consolidated baseline.

**This matrix does not approve the stack, dependencies, design tool, test tools, legal interpretations, Phase B execution or PR #1 merge.** The full synthesis remains uncommitted pending owner review.


**Snapshot discipline:** C-14 is a frozen historical snapshot. Do not update its commit counts on every commit. Current branch/PR state must be verified using the procedure and timestamped evidence entries in [ADR-0001](../../docs/adr/ADR-0001-research-branch-and-owner-review-boundary.md).
