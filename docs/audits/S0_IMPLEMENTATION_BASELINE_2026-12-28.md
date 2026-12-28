# S0 — KVR Studies implementation baseline and decision ledger

**Observation date:** 2026-12-28 (UTC; GitHub connector does not expose exact per-call observation time).
**Repository:** `googulthalli/ELMS`
**Product:** KVR Studies (web + Android)
**Working branch:** `audit/s0-implementation-baseline-2026-12-28`
**Base branch:** `research/learnyst-competitor-product-features-2026-12-27`
**Audited branch / HEAD:** `research/learnyst-competitor-product-features-2026-12-27` @ `f37035f65bb99df96fcf5224f7084278cc1cdb03`
**Default branch:** `main` @ `7bc6daeea484d91a2ad0d8eb0d171aac1a7f08af`
**Related decisions:** PR #9 (owner-merged canonical-repository decision), Issue #5 (D-01/S0), Issue #3 (T5), Issue #4 (T6)
**Status:** Evidence-backed source baseline; architecture/runtime decisions remain PROPOSED or DEFERRED. This document does not approve implementation technology or dependencies.

> Snapshot discipline: source facts are tied to the audited branch and full SHA above. The repository owner reports that their local clone returned `false` for `git rev-parse --is-shallow-repository`. The local clone is not mounted in this assistant execution environment, so this result is owner-reported and not independently reproduced here. Commit counts in this audit use GitHub's compare API, not local `git rev-list` output.

## 1. Executive result

**Repository purpose is resolved; technical implementation baseline is not.**

The owner confirmed in PR #9 that ELMS is the canonical engineering repository for building, testing and shipping both the KVR Studies web application and Android application. PR #9 was merged at `2026-12-28T00:36:23Z`, producing research HEAD `f37035f65bb99df96fcf5224f7084278cc1cdb03`. No second application repository is required or should be requested.

At that research HEAD, the complete recursive tree API response is not truncated and contains:

- 97 blob/file entries;
- 46 subtree entries;
- 143 total entries;
- 0 submodule entries.

The tracked tree is a product-requirements, architecture-proposal, fixture, documentation and agent-skills corpus. It does **not** establish an implemented website, API/backend, Android app, renderer runtime, deployment topology, application package manifest/lockfile, reproducible application build, or CI pipeline.

The product requirements are sufficiently mature to create a disciplined system design and a first vertical-slice contract. They are not a substitute for the missing implementation baseline. The next step is to close source inventory, resolve a small set of owner/technical-owner decisions, and then approve one thin, reproducible vertical slice—not to install the entire proposed tool ecosystem.

## 2. Authority and source hierarchy

Apply the precedence already documented by the requirements traceability matrix:

1. Owner-confirmed decisions, including the canonical ELMS repository decision in PR #9.
2. Current KVR Product Owner Direction and MVP 0 scope.
3. Owner-merged PR #2 for independently saleable subject-wise products and the optional one-level flat Mega Bundle.
4. Normative math, educational-content/visual-markup and external-LLM authoring contracts for their respective domains.
5. T5/T6 issue evidence and explicit execution authorizations.
6. Product research and competitor matrix as context, not a mandate to reproduce competitor features.
7. Stack/toolchain, design, quality and hosting documents as proposals only.

Labels used in this ledger:
- **CONFIRMED** — owner decision or direct source fact.
- **REQUIRED** — normative product/contract requirement.
- **PROPOSED** — candidate, recommendation or design direction not approved as a technology/operational decision.
- **OPEN** — requires an owner/technical-owner decision or additional evidence.
- **NOT PRESENT** — not found in the tracked tree at the audited SHA; bounded to that tree.
- **NOT VERIFIED** — connector or available evidence did not establish the fact.
- **NOT RUN** — no execution evidence exists.

## 3. Owner-confirmed product baseline

### 3.1 Product identity and operating model

| Item | Current disposition | Evidence |
|---|---|---|
| Customer-facing product | **CONFIRMED:** KVR Studies | Owner Direction, PR #9 and Issue #5 |
| Engineering repository | **CONFIRMED:** `googulthalli/ELMS` | Owner-merged PR #9 |
| Delivery surfaces | **CONFIRMED:** website application and Android application | Owner Direction and PR #9 |
| Business model | **CONFIRMED:** one owner-operated academy selling directly to learners; not multi-academy SaaS | Owner Direction §§1–4 |
| Market focus | **CONFIRMED:** AP and Telangana competitive-exam aspirants | Owner Direction §§2–3 |
| Shared services | **REQUIRED:** web and Android use the same authoritative identity, catalogue, content, commerce, entitlement, attempt and result services | Owner Direction §4.2 |
| Owner/admin experience | **REQUIRED:** web-based workspace; no separate Android admin app in MVP 0 | Owner Direction §§1 and 5.6 |
| Product package model | **CONFIRMED:** subject-wise packages may be sold independently; optional flat multi-subject Mega Bundle | PR #2 merged 2026-12-27T18:29:43Z |
| Initial commercial breadth | **PROPOSED / OPEN:** start with the first 1–3 content-ready saleable exam streams; exact streams/products/prices/validity need owner freeze | Owner Direction §§2.2, 11; traceability D-02 |
| Purchase model | **PROPOSED:** one-time purchases and free/sample products before subscriptions | Owner Direction §2.2 and §6 |
| Android billing | **OPEN:** consumption-only website-purchase access is an option to evaluate; Play Billing / India programme requires current policy, legal and commercial review before shipping | Owner Direction §5.2 |

### 3.1.1 Current external platform and security baselines (source-verified; decisions remain owner-controlled)

| Area | Evidence-backed current baseline | S0 disposition |
|---|---|---|
| Web/API security verification | OWASP ASVS 5.0.0 defines three risk-based verification levels. OWASP guidance says Level 2 is appropriate for most applications; Level 3 is intended for highest-assurance/high-value systems. KVR handles learner accounts, personal learning records, access entitlements, exam integrity and planned payments. | **PROPOSED:** adopt ASVS 5.0.0 Level 2 as the baseline for the web application and APIs, with a documented risk review identifying any Level 3 controls to elevate for payment, privileged administration, account recovery, and exam integrity. This is a recommendation, not an owner-approved security policy or a claim of compliance. Product/security owner must ratify the target and tailored applicability profile before S0 acceptance. |
| Google Play target API | Google Play's official target API requirement states that, starting 31 August 2026, new apps and app updates must target Android 16 (API 36) or higher (with stated platform-specific exceptions not relevant to a standard phone/tablet app). | **REQUIRED for a new standard Android Play submission on the stated date:** plan for target API 36 or higher. This is a store submission target, not a minSdk decision and not a selected Android framework/toolchain. Recheck immediately before release. |
| Noto Sans Telugu font licence | Google's official Google Fonts repository metadata for `ofl/notosanstelugu` declares `license: "OFL"`; the official `OFL.txt` identifies SIL Open Font License 1.1. The licence permits bundling/embedding/redistribution with software subject to its conditions, including retaining the copyright notice and licence with distributed copies. | **SOURCE VERIFIED:** SIL OFL 1.1. Before distribution, pin the exact font release/commit and retain its corresponding OFL and copyright notice. This verifies the upstream licence, not the suitability of a particular font binary/version or permission to bundle a different font build. |

Primary references:
- OWASP Developer Guide, ASVS levels and selection guidance: https://devguide.owasp.org/en/08-culture-process/04-asvs/
- OWASP ASVS 5.0.0 official project repository: https://github.com/OWASP/ASVS/tree/v5.0.0
- Google Play target API requirement: https://developer.android.com/google/play/requirements/target-sdk
- Google Fonts official Noto Sans Telugu metadata: https://github.com/google/fonts/blob/main/ofl/notosanstelugu/METADATA.pb
- Google Fonts official Noto Sans Telugu SIL OFL 1.1 text: https://raw.githubusercontent.com/google/fonts/main/ofl/notosanstelugu/OFL.txt

**Security owner decision still open:** approve or replace the proposed ASVS Level 2 baseline and approve the targeted Level 3 elevation profile. Do not describe KVR Studies as ASVS-compliant until scoped requirements have been implemented and independently evidenced.

### 3.2 MVP 0 user outcome

MVP 0 is not a generic video-course LMS. Its central outcome is:

**A learner discovers a KVR product, registers, gets access, practises, receives a trustworthy result, and returns; the owner can create/review/publish products, receive reconciled payment and understand basic sales/usage.**

The owner-direction document defines a substantially broader acceptance journey, including secure XLSX/CSV import, content review, shared web/Android entitlements, backups, security/privacy, rendering/accessibility and controlled pilot. Those requirements must be decomposed into release slices rather than all built before the first proof of value.

### 3.3 Deliberate MVP 0 exclusions

Do not pull the following into the first shipment without a new owner decision and evidence: multi-academy tenancy/white-label, iOS, enterprise SAML/SCIM, recurring subscriptions/autopay, nested bundles/coupon stacking, affiliate commissions, physical fulfilment, AI tutor/generation/adaptive plans, video/live-class/community/SCORM platform, advanced leaderboards, claims of unbreakable DRM, complex marketing automation or enterprise BI/helpdesk.

This scope reduction is an explicit product strategy, not a permanent prohibition on later investment.

## 4. Product requirements mapped to the implementation baseline

The requirements traceability matrix covers 26 domains. This section records the current implementation evidence/gap without duplicating the source matrix.

| # | Domain | Requirement maturity | Implementation baseline at audited HEAD | Next evidence needed |
|---:|---|---|---|---|
| 1 | Product strategy/commercial scope | Owner direction + MVP 0 proposal | No app or live catalogue | Owner selects first 1–3 streams, first paid/free offers, price, validity, refund rules and initial success measures |
| 2 | User research/personas/journeys | Personas/journeys described; research not evidenced | No validated usability baseline | Learner/operator interviews, task flows and first usability acceptance |
| 3 | UX/UI system | Design capabilities and workflows proposed | No IA, screen inventory, tokens, wireframes, prototype or component library found | Approve design owner, prototype scope and acceptance |
| 4 | Public website/learner web | Detailed P0 page/flow requirements | No frontend source, app manifest or build entry point found | Route/page inventory, error/loading/empty states, SEO and mobile acceptance |
| 5 | Android learner app | Learner capabilities and shared-backend direction | No Android project/Gradle wrapper/signing configuration found | Native/cross-platform decision, API/device matrix, distribution and billing policy review; Google Play new-app target API 36+ from 31 Aug 2026 is a current submission requirement |
| 6 | Identity/authz | Shared learner identity and scoped staff access required | No auth implementation or role matrix tests found | Threat model, role × action × resource matrix, session/recovery rules |
| 7 | Question bank/content governance | Reusable bank, versions, editorial states and provenance specified | No canonical machine-readable production schema or persistence implementation found | Data dictionary, versioning and approval contract |
| 8 | Import/editorial workspace | Secure XLSX/CSV import, staged correction and re-verification required | No upload/parser/editor implementation found | Import state machine, file safety contract, field mapping and idempotent commit schema |
| 9 | Math/visual/publishing | Normative source contracts and six T6 fixture inputs exist | KVR SVG renderer implementation/runtime not found; no rendering evidence | T5 evidence, schema ownership, bounded renderer contract and separately authorized checks |
| 10 | Test design/attempt engine | Exam templates, server timing, save/resume/submit and snapshots specified | No attempt service/state machine code found | Formal attempt states, concurrency/retry/fault cases and scoring invariants |
| 11 | Test series/scheduling | Series → Set → Test model described | No scheduling implementation | Distinguish content release, window, attempt limit and entitlement expiry in contract |
| 12 | Results/analytics/revision | Basic results, bookmarks and revision scope described | No scoring/results implementation | Score oracle, historical result/version behavior and initial reporting scope |
| 13 | Commerce/payment/entitlement | One-time catalogue, order/payment/entitlement concepts described | No gateway, webhook or entitlement implementation | Provider choice, signature verification, idempotency, refund/settlement reconciliation |
| 14 | Staff/admin | Minimal owner/content/commerce/support workspace required | No role-bound admin application | Owner workflows and permission matrix |
| 15 | Notifications/marketing | Transactional notifications P0; marketing permission controls | No notification integration | Channel purpose, consent/revoke/frequency policy |
| 16 | Support/service ops | Support entry points required | No service workflow or support policy | Owner support hours, escalation and response expectations |
| 17 | Accessibility/localisation | Telugu/English, learner-selected language and accessible visual/math behavior required | No UI, fonts, device or AT evidence | Language policy, Unicode/font corpus, web/Android screen reader and keyboard tests; WCAG target approval |
| 18 | Security/privacy | Secure intake, least privilege, server-side access, audit and privacy controls required | No app threat model or security implementation | Data inventory, age handling, lawful basis, retention, export/deletion and launch legal review |
| 19 | Data architecture/migrations | Domain vocabulary/invariants described | No schema, ERD, migrations or database runtime found | Canonical data dictionary/ERD, migration and restore contracts |
| 20 | APIs/webhooks | Shared authoritative services required | No API specification/entry point or webhook implementation found | OpenAPI/API boundary, error/idempotency and integration contracts |
| 21 | Testing/quality | Extensive test strategy candidates and fixture inputs | No product test suite or CI execution evidence | Stack-specific test map, test data policy, deterministic oracles and verification reports |
| 22 | Developer experience/toolchain | Python/Node/Android proposals and candidate requirements | No approved runtime, app manifest or lockfile found | Select one toolchain per actual project and produce reproducible locks |
| 23 | CI/CD/release | Quality/release expectations specified | No tracked `.github/workflows/*` files in audited tree; no runs/statuses returned for PR #11 head | Owner-approved CI plan, exact workflow, branch protections, artifact/release policy |
| 24 | Infra/storage/cost | Local/batch rendering and portable assets proposed | No hosting/database/object-storage config found | Costed target, region, data residency, egress, backup and billing-safeguard decision |
| 25 | Observability/SRE | Logs/metrics/traces/SLO/recovery goals described | No telemetry, SLO or incident runtime found | Owner-set SLO/RPO/RTO after workload baseline and restore/runbook plan |
| 26 | Docs/governance/change | Source-traceability, ADR, owner gates and 32-skill pack present | Current branch controls need hardening; requirements matrix still has stale D-01 wording | Keep decision/verification ledger current; owner decides governance/skill-pack changes |

This table is an implementation gap matrix, not a claim that every P0 item must ship in the first build. The Owner Direction MVP 0 sequence and exclusions govern priority.

## 5. Repository implementation inventory — exact source boundary

### 5.1 Audited tree

- Repository: `googulthalli/ELMS`
- Audited branch: `research/learnyst-competitor-product-features-2026-12-27`
- Audited HEAD: `f37035f65bb99df96fcf5224f7084278cc1cdb03`
- Raw recursive tree: `truncated=false`
- Entries: 143 = 97 blobs + 46 trees; zero submodule entries.

### 5.2 Present source groups

| Group | Present evidence |
|---|---|
| Product/requirements | MVP 01, owner direction/MVP 0, product research, competitor matrix, requirements traceability, stack/toolchain proposal |
| Domain contracts | Educational content/visual markup, math, external-LLM authoring, rendering/hosting strategy |
| Dependency governance | Candidate dependency and map-data licence register; draft `requirements-p0.txt` / `requirements-dev.txt` |
| Fixtures | Six subject JSON fixtures, manifest and Phase-A README |
| Agent operations | 32 skills, Agent Skills Guide, overlay manifest, compatibility/portability catalogue, templates, trigger-case examples, validator |
| Governance/audit | ADR-0001, D-01 decision record, prior audit and builder-instruction documents |

### 5.3 Missing from this tracked tree

No path was found for:
- `package.json`, npm/pnpm/yarn lockfile or frontend build manifest;
- `pyproject.toml`, Python package manifest or resolved Python lockfile for an application;
- Android `settings.gradle*`, `build.gradle*`, `gradlew`, Gradle wrapper properties, manifest or app module;
- Dockerfile/container build context or deployment manifests;
- OpenAPI/API runtime entry point or backend application package;
- KVR SVG renderer source/entry point;
- application test directories/suites;
- tracked `.github/workflows/*` workflow files.

The two `requirements-*.txt` files are under `IDEATION/AGENTS PROPOSED PRODUCT OVERALL FEATURES/`. They explicitly say DRAFT / NOT APPROVED / NOT INSTALLED. `requirements-p0.txt` has Matplotlib 3.11.2 as a candidate, leaves direct dependencies unpinned and does not constitute a lockfile. `requirements-dev.txt` lists unpinned development candidates. Neither is an app dependency manifest or install authorization.

### 5.4 What this audit does not prove

This tree audit does not establish the absence of unlisted private remotes, external services, historical commits not reachable from the inspected ref, local ignored files, generated artifacts, or external LFS objects/configuration. The owner reports that the local checkout returned `false` for `git rev-parse --is-shallow-repository`; this assistant environment cannot access that checkout to independently reproduce the command. No local `git status`, build, test or package command was run here.

## 6. Shared domain and system invariants to preserve

The owner-direction document already defines a useful domain vocabulary. The first data-model contract should cover, at minimum:

- Exam/ExamFamily, Subject, Topic;
- Question and immutable QuestionVersion;
- Test, TestSet, TestSeries and ExamTemplate;
- Product, Order, PaymentTransaction and Entitlement;
- Attempt, Answer and Result;
- Bookmark and RevisionItem;
- SupportEnquiry and AuditEvent;
- ImportJob, ImportRow, ImportIssue, immutable ImportSourceArtifact, SanitisationEvent and ImportCommit;
- QuestionRevision and QuestionApproval.

The most important invariants already required by the source contracts:

1. One backend is authoritative for identity and entitlement across website and Android.
2. A payment UI/client cannot grant access; the backend verifies payment and grants an entitlement at most once.
3. The server owns exam timing, final submission and scoring; the result refers to the exact question/answer-key/marking-rule versions.
4. Attempts survive interruption and can resume without lost answers or duplicate final submissions.
5. Editing a question creates a new version and cannot rewrite historical attempts/results.
6. Original import files remain immutable; parsed/sanitised/corrected working copies and each transformation remain traceable.
7. Import retries/commits are idempotent; blocking errors prevent commit; warnings require an authorized reason.
8. External LLMs are untrusted file authors, not API/database users; arbitrary HTML/CSS/JS/Python is never executed or injected.
9. Only allow-listed typed visual payloads reach a bounded trusted renderer; output is derived, versioned and cached.
10. Language selection is explicit; preserve Telugu combining behavior, mathematical text, meaningful spacing and accessible non-colour-only meaning.

The first schema/ERD must turn these into testable entities, transitions and constraints before persistence code is chosen.

## 7. Candidate architecture — comparison, not approval

The product direction imposes a few architecture constraints irrespective of framework:

- one KVR Studies product and one source of truth;
- web discovery/admin and Android learner client;
- shared APIs/domain rules for identity, access, attempts and scoring;
- controlled file import and human editorial review;
- render expensive visuals at import/review/publication time, not at question-open time;
- portable content and immutable version identity.

The stack proposal recommends a modular monolith and lists FastAPI or Django/DRF, React/Next.js or simpler SSR, PostgreSQL, Kotlin/Compose and a bounded Python rendering worker as candidates. None is selected.

| Decision area | Candidate paths in existing proposal | Evidence to compare before selection | Current decision |
|---|---|---|---|
| Backend | FastAPI API-first; Django/DRF integrated application/admin | Owner's maintenance capacity; admin workflow; auth/session maturity; API needs; background task model; operational simplicity | OPEN — no framework selected |
| Web | React/Next.js/TypeScript; simpler server-rendered web | Public SEO/content page needs; exam-player interaction; bundle/performance; accessibility; shared API; low-cost hosting and owner maintainability | OPEN — no framework selected |
| Android | Kotlin/Jetpack Compose; cross-platform alternative | Android-only scope; device/API support; Play policy; offline/resume; accessibility; signing and maintenance capacity | OPEN — no framework selected |
| Database | PostgreSQL candidate; major TBD | Relational invariants, transaction/idempotency needs, host support, backup/restore, extension and upgrade compatibility | OPEN — no engine/version selected |
| Rendering | Local/batch Python worker; KaTeX; KVR-controlled SVG primitives; cached assets | Exact renderer implementation and boundary; P0 fixtures; fonts/licences; T5 evidence; CPU/memory/time/output bounds | OPEN — no runtime or dependencies approved |
| Storage | Private object storage and content-hash assets candidate | Privacy/retention, access control, region, cost, egress, backup and portability | OPEN — no provider selected |
| Async work/cache | Start with simplest database/job approach; add service only if measured need | Import/render latency, workload, job reliability, operational burden, exact licence | OPEN — no separate Redis/queue chosen |
| Quality toolchain | pytest/Playwright/Android test tools/accessibility and security scanners are proposals | Actual framework, supported clients, risk profile, runnable exact commands, host/CI availability | OPEN — no test stack or tool pins |
| CI/release | GitHub Actions candidate | Owner approval, exact app repo workflows, protected branch model, required status check, artifact provenance and rollback | OPEN — no workflow authorized |
| Hosting/operations | Small staged host / OCI Always Free assessed as option | Cost ceiling, region, support/SLA, database, backup, monitoring, access and free-tier limitations | OPEN — no target selected |

### Decision recommendation

Continue the proposed **modular-monolith-first evaluation** because one owner-operated business does not currently justify distributed services. Keep the shared backend mandatory. Do not select FastAPI/Django, Next.js/SSR, Kotlin/cross-platform, PostgreSQL major, Python/Node patch, object-storage vendor or queue/cache until the comparison is grounded in the actual implementation and owner capacity.

This recommendation is a decision method, not an architecture approval.

## 8. First shipment slice — acceptance contract

After S0 has an approved toolchain and reproducible development environment, build the smallest meaningful synthetic journey:

**Browse one sample package → start a practice attempt → answer/save → submit → see deterministic result.**

Acceptance criteria:
1. Synthetic package and questions are versioned and validated before publication to the test environment.
2. The learner sees product/test availability from the backend, not a hardcoded client assumption.
3. Attempt start captures the exact test, question, answer-key and marking-rule versions.
4. Answer save is retry-safe; simulated connection interruption does not lose already acknowledged answers.
5. The server controls the timer and submission transition.
6. Repeated submission requests cannot create multiple final results.
7. Score uses an independent fixture oracle and immutable marking configuration.
8. Result and review are restricted to the test environment's explicit entitlement/visibility state.
9. Error, timeout, resume, expired attempt and already-submitted states have explicit behavior.
10. The same API semantics can support the web learner journey and Android client without duplicated scoring/access logic.

Out of scope for this first proof: real payment gateway, production learner data, public hosting, Android store release, broad analytics, specialist renderers and nonessential notifications. A thin web or API proof does not close Android parity or production shipment.

## 9. Open decisions and owners — do not silently fill gaps

| ID | Decision | Status / next owner action |
|---|---|---|
| D-01 repository identity | RESOLVED | ELMS confirmed by PR #9. Do not ask for another repo. |
| D-01 technical implementation baseline / Issue #5 | OPEN | Approve S0 baseline and name technical decision owners; choose web/API/Android stack as separate decisions. |
| D-17 application security verification target | OPEN — recommendation recorded | Proposed ASVS 5.0.0 Level 2 baseline plus risk-justified Level 3 elevations; product/security owner must ratify the target and applicability profile. |
| D-02 first 1–3 exam streams and question types | OPEN | Product owner selects from content readiness and demand. |
| D-03 launch languages and bilingual content | OPEN | Product owner freezes the languages/content actually prepared; language remains learner-selectable. |
| D-04 web and Android technologies | OPEN | Technical owner compares candidates and records ADR; no package/SDK work before acceptance. |
| D-05 runtimes, package managers, locks | OPEN | Technical owner records exact target runtimes and one lock strategy per stack; T5 evidence before dependency approval. |
| D-06 payment provider and Android digital purchase model | OPEN | Owner/legal/commerce review; live platform terms rechecked immediately before submission. |
| D-07 hosting, database, object storage and backups | OPEN | Cost/region/recovery comparison; no service provisioned. |
| D-08 Redis/queue | DEFERRED | Prove a workload requirement before adding a separate service; T5 licence review if considered. |
| D-09 UX design owner/tool | OPEN | Assign design decision owner and minimum screen/prototype deliverables. |
| D-10 test stack/release gate | OPEN | Map checks after framework selection; no CI change without owner approval. |
| D-11 SLO/RPO/RTO | OPEN | Owner sets measurable targets after workload and recovery baseline. |
| D-12 child/minor handling | OPEN | Product/legal review before collection/processing of real learner data. |
| D-13 privacy retention/export/deletion/lawful basis | OPEN | Legal/privacy mapping for Indian user base; record product and operational obligations. |
| D-14 launch support hours/escalation | OPEN | Owner defines a realistic service commitment. |
| D-15 T6 static JSON Schema validation | NOT AUTHORIZED | Issue #4 requests the exact phrase `AUTHORIZE T6 STATIC JSON-SCHEMA VALIDATION`; also requires T5 evidence for selected validator release before install/execute. |
| D-16 MVP 0 scope freeze | OPEN | Owner accepts the first catalogue and the bounded learner journey. |

## 10. Independent gates retained

### T5 — dependency, asset and licence evidence

**NOT COMPLETE.** The candidate register still requires exact-release provenance, transitive/native dependency evidence, digests, licences, font asset licences/embedding obligations, map data/tile terms and target platform compatibility. Nothing in this report selects or approves a dependency. Do not install a package or generate assets under this S0 work.

### T6 — static schema validation and rendering are distinct

Phase A inputs are authored: six synthetic JSON fixture files, manifest and README. Historical verification includes JSON parsing and relative-reference resolution, not JSON Schema validation, rendering or smoke execution.

The latest Issue #4 owner-authorization request is narrow:
1. Author a Draft 2020-12 schema for the existing `kvr-p0-visual-fixture/1.0` envelope as source-only documentation.
2. Record exact release, provenance, integrity and licence for the chosen `jsonschema` validator in T5.
3. Only after T5 evidence and the exact owner phrase `AUTHORIZE T6 STATIC JSON-SCHEMA VALIDATION`, create a disposable validation environment and validate the six fixtures plus manifest.

That phrase does not authorize rendering, asset generation, smoke tests, CI, cloud provisioning or application builds. Other Phase B actions remain blocked.

### Skills validator

Historical result: exit 1 with 2 of 32 skills failing. Not re-executed during this remote S0 audit. Skill-pack or validator changes require owner approval and SkillOps; this report makes no such edit.

### CI/source-control

No tracked workflow files were found in the audited research tree; PR #11 head returned no workflow runs and no combined statuses when queried. Current governance risks are documented in Round-10. CI, branch protection, CODEOWNERS and rulesets require owner approval before changes.

## 11. S0 exit criteria

S0 can be marked complete only when the following are documented and owner-reviewed:

- [ ] Repository source inventory at a current exact research SHA, with refs/tree/submodule/LFS caveats and local clone shallow-state either verified or explicitly marked not available.
- [ ] Product/security owner ratifies the ASVS 5.0.0 target level and risk-based applicability/elevation profile; current recommendation is Level 2 baseline with selected Level 3 controls subject to documented threat/risk review.
- [ ] Android delivery plan records Google Play target API 36+ as the minimum for new standard phone/tablet app submissions from 31 August 2026; revalidate at release.
- [ ] Font asset decision records the exact Noto Sans Telugu upstream revision and includes the official SIL OFL 1.1 text and copyright notice if bundled.
- [ ] Approved or explicitly deferred architecture decisions for web, API/backend, Android, database, rendering, data storage and hosting.
- [ ] Named decision owners and dates for all open D-02…D-16 decisions.
- [ ] One versioned domain/data dictionary and an ERD or equivalent contract for the learner practice journey.
- [ ] Explicit attempt state machine, idempotency, scoring oracle and version-snapshot rules.
- [ ] First launch product streams, content languages, package/pricing/validity and legal/purchase model frozen by owner.
- [ ] Development/build/test commands identified for the chosen stack; no guessed commands.
- [ ] T5/T6 boundaries linked and still reflected accurately.
- [ ] First thin vertical slice has a reviewable spec and test matrix.

Issue #5 stays OPEN until its acceptance criteria are satisfied. Completing this document is progress evidence, not D-01 closure and not permission to begin production implementation.

## 12. Source references and exact blob evidence

All source files below were fetched from research branch `research/learnyst-competitor-product-features-2026-12-27` at `f37035f65bb99df96fcf5224f7084278cc1cdb03`.

| Source | Blob SHA | Use |
|---|---|---|
| `docs/decisions/D-01_APPLICATION_REPOSITORY_AND_RUNTIME_OWNER_INTAKE.md` | `cd8cfb77ff1f5fc4b6bb42f2554037e83bd7cadf` | Repository-purpose decision and technical baseline scope |
| `IDEATION/.../KVR_STUDIES_PRODUCT_OWNER_DIRECTION_AND_MVP0_SCOPE_v1.0.md` | `2a3fa05789ddf2fa972f04773ad921e91c6d1ee3` | Owner product direction, MVP 0, invariants, release gate |
| `IDEATION/.../KVR_REQUIREMENTS_TRACEABILITY_AND_OWNER_DECISIONS_v1.0_DRAFT.md` | `159d96de9f32c44bf1ea7bfa25caef529f7dacd0` | 26 domains, 16 decisions, conflicts |
| `IDEATION/.../KVR_PROPOSED_STACK_TOOLCHAIN_AND_REQUIREMENTS_v1.0.md` | `a2917aa916139b9ceae694921a3498f653124594` | Candidate stack/toolchain only |
| `IDEATION/.../KVR_EDUCATIONAL_CONTENT_AND_VISUAL_MARKUP_CONTRACT_v1.0.md` | `1abde6c0f309ac420d37341bef9852dba47c3093` | Versioned content and typed visual contract |
| `IDEATION/.../KVR_MATH_EQUATION_CONTENT_CONTRACT_v1.0.md` | `2581bfe217206bce6563993adf7c08dcca915c85` | TeX authoring/rendering contract |
| `IDEATION/.../KVR_ZERO_BUDGET_RENDERING_AND_HOSTING_STRATEGY_v1.0.md` | `6c80941b1783cd278e34cc2affbaced151de37ac` | Render-at-import/publish, static cached assets |
| `IDEATION/.../fixtures-p0/README.md` | `e0257daff8716da27e1f3e31f36c87cd76900038` | Six Phase-A fixture definitions and NOT EXECUTED boundary |
| `IDEATION/.../fixtures-p0/manifest.json` | `dc40a679cfcab4df13c4748f8aaddfc197994664` | Fixture pack schema/version/status and no-execution constraints |
| `IDEATION/.../requirements-p0.txt` | `7dd1d02c40345310fb751bf5c6d958ed88f34293` | Draft candidate, not lockfile/install permission |
| `IDEATION/.../requirements-dev.txt` | `32a85c7886d3967f1b13d1eb4dc73804db713aa3` | Unpinned dev candidates, not install permission |

## 13. Commands and verification performed for this S0 snapshot

| Operation | Evidence | Result |
|---|---|---|
| Live PR #11 refresh | GitHub PR metadata | OPEN / DRAFT / MERGEABLE / UNMERGED; head `fe8b72aa0cbf63073e00dd64cd6daa33c6c0731b` at refresh |
| Live Issue #5 refresh | GitHub issue metadata | OPEN; Issue #5 remains technical S0 baseline |
| Branch refs | GitHub branch endpoints | Research `f37035f65bb99df96fcf5224f7084278cc1cdb03`; main `7bc6daeea484d91a2ad0d8eb0d171aac1a7f08af` |
| Recursive tree | Git Trees API, recursive | `truncated=false`; 97 blobs, 46 trees, 143 entries, 0 submodules |
| Tracked path inventory | Recursive tree path list | No app runtime/lock/build/workflow/Android/renderer entry point found |
| Source reads | GitHub file API | Product owner direction, traceability matrix, stack proposal, content/math contracts, fixture plan and decision/guardrail documents read |
| Local clone shallow check | Owner-reported `git rev-parse --is-shallow-repository` | `false` per owner verification; not independently reproduced because local checkout is not mounted in this assistant environment |
| Local validator/JSON schema check | Python execution | NOT RUN |
| App build/tests/renderer/visual/accessibility/security scans | Runtime execution | NOT RUN |
| CI/workflow runs | PR head metadata/status query | No workflow runs and no combined statuses returned for PR #11's audited head; not a CI pass |
| Package installation/network rendering | Execution | NOT RUN |

**Disposition:** S0 source discovery advanced; architecture, product scope and runtime approvals remain open. No application code or dependency changes are included in this audit increment.
