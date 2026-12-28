# Round-11 — Live repository state, architecture options and shipment gates

**Observation date:** 2026-12-28 UTC  
**Repository:** `googulthalli/ELMS`  
**Product:** KVR Studies — web application + Android application  
**Working branch:** `audit/round11-live-state-and-architecture-2026-12-28`  
**Base branch:** `research/learnyst-competitor-product-features-2026-12-27`  
**Base / audited HEAD:** `8950221ce6678e612112261c69ebd0e9aa5404ca`  
**Default branch:** `main` @ `7bc6daeea484d91a2ad0d8eb0d171aac1a7f08af`  
**Disposition:** Live-state correction, source-backed architecture recommendation and next-shipment plan. Documentation only. No app code, dependencies, CI, rulesets, secrets, infrastructure, production data or deployment changed.

> This report supersedes earlier live-state numbers where refs have moved. Earlier audit reports remain immutable historical observations.

## 1. Executive decision

ELMS is the owner-confirmed canonical engineering repository for KVR Studies web and Android. The owner-merged PR #9 settled repository identity. Subsequent owner merges #10, #11, #12 and #13 advanced the research branch. The latest observed research HEAD is `8950221ce6678e612112261c69ebd0e9aa5404ca`.

**The next critical path is an approved technical baseline followed by S1, a reproducible application skeleton.** Do not jump directly to a full LMS, payments, rendering, or Android parity. The tracked tree still has no application runtime or build entry point. The candidate stack document is explicit that its options are proposals, not approved choices.

Recommended direction for owner/technical-owner review:

1. One modular-monolith backend and one authoritative data model shared by web and Android.
2. Prefer a Django-centred application over a FastAPI-only backend for this owner-operated product because the project needs substantial staff/content administration, authentication, permissions, relational workflows and a mobile API. Django's integrated admin/auth/ORM reduces the amount of bespoke operator tooling; Django REST Framework can expose the shared mobile API.
3. Start the web experience with server-rendered pages and progressive enhancement unless product/SEO/interaction requirements demonstrate a need for a separate React/Next.js frontend. Avoid two frontend build systems at the first shipment.
4. Use native Kotlin + Jetpack Compose as the Android candidate; Android's official developer guidance is now Compose-first. Keep web and Android as clients of the same server contracts.
5. Use PostgreSQL as the relational source of truth. PostgreSQL 18 is the conservative maturity candidate; PostgreSQL 19 is newly released and supported, but should be selected only after host/extension/backup compatibility is verified.
6. Do not add microservices, Redis, Kafka, Kubernetes or a separate search service before measured need. Start with bounded in-process/background work or a database-backed outbox/job pattern if the approved hosting/runtime supports it.
7. Keep exact versions, package manager, hosting provider, payment provider and deployment topology DEFERRED until compatibility, cost, operational ownership and T5 evidence are complete.

These recommendations are recorded in [proposed ADR-0002](../adr/ADR-0002-proposed-kvr-studies-application-architecture.md); the ADR is not accepted. Human approval is still required for consequential framework/runtime/database, hosting, payment and release decisions.

## 2. Live repository and PR reconciliation

### 2.1 Branches

| Role | Ref | Full SHA | Observation |
|---|---|---|---|
| Default | `main` | `7bc6daeea484d91a2ad0d8eb0d171aac1a7f08af` | Unchanged |
| Product/spec integration | `research/learnyst-competitor-product-features-2026-12-27` | `8950221ce6678e612112261c69ebd0e9aa5404ca` | Current audited HEAD |
| This report's working branch | `audit/round11-live-state-and-architecture-2026-12-28` | Initial PR head `c0a11412b10725a6e29f1c3fc529492db13cae5f`; subsequent documentation commits are recorded in live PR #15 metadata | Isolated documentation proposal; compare counts are in PR #15 |

GitHub compare `main...research` reports **135 commits ahead / 0 behind**, with 34 changed paths. The recursive tree response is not truncated and contains 151 entries: 104 blobs, 47 tree entries, zero submodules.

### 2.2 PR state as observed

| PR | Working branch | Base | Current state | Merge commit |
|---|---|---|---|---|
| #8 | `audit/round8-post-merge-state-correction-2026-12-28` | research | MERGED | `906066bacf92c52592f3d8b1f918c47b75e051bf` |
| #10 | `audit/round9-live-baseline-and-shipment-plan-2026-12-28` | research | MERGED | `1c2b0db3a8946dd26a8387f4ba1ea9f5c9e20ae6` |
| #11 | `audit/round10-governance-and-baseline-reconciliation-2026-12-28` | research | MERGED | `e864c4a184fdd36a926c3900233fd9dfb6d7fe6e` |
| #12 | `audit/s0-implementation-baseline-2026-12-28` | research | MERGED | `7d59f99ecab501718276dd746bf5d365af1e8642` |
| #13 | `spec/mvp0-practice-attempt-contract-2026-12-28` | research | MERGED | `8950221ce6678e612112261c69ebd0e9aa5404ca` |
| #1 | research | main | OPEN / DRAFT / UNMERGED | Not merged |

PR #13 is not open/draft anymore. Its v1.0 practice-attempt contract and v1.1 hardening addendum are present in research. The contract defines 42 acceptance scenarios and is documentation/specification evidence, not executed behavior.

PR #1 remains owner-controlled. Its head is research SHA `8950221ce6678e612112261c69ebd0e9aa5404ca`, base is main SHA `7bc6daeea484d91a2ad0d8eb0d171aac1a7f08af`, and it remains OPEN / DRAFT / UNMERGED. Do not merge or mark ready as part of this task.

### 2.3 Earlier reports that are now stale

Round-9 and Round-10 correctly recorded their own observation-time state, but their live PR statements have aged:
- Round-10 said PR #10 and #11 were open/draft; both are now merged.
- Round-10 said PR #8 was open/draft; it is now merged.
- The Issue #5 comments describing PR #12 and #13 as open/draft are historical; both are now merged.
- The Round-10 audited research SHA `f37035f65bb99df96fcf5224f7084278cc1cdb03` is not current. PR #12 advanced it to `7d59f99ecab501718276dd746bf5d365af1e8642`; PR #13 advanced it to `8950221ce6678e612112261c69ebd0e9aa5404ca`.

No historical report was silently rewritten. This Round-11 checkpoint and the updated builder instructions supersede stale live-state instructions while preserving the audit trail.

## 3. Implementation baseline — what is and is not in the tree

The recursive tree at research HEAD has:
- 151 total tree entries; 104 blobs; 47 tree entries; zero submodules; `truncated=false`.
- Top-level areas: `.agents`, `IDEATION`, `docs`, and repository guidance/README files.
- Candidate `requirements-dev.txt` and `requirements-p0.txt` only under `IDEATION/AGENTS PROPOSED PRODUCT OVERALL FEATURES/`.

A tracked-path scan found no:
- `package.json`, npm/pnpm/yarn lockfile;
- `pyproject.toml`, `uv.lock`, Poetry/Pipenv lock or application Python package;
- Android `settings.gradle*`, `build.gradle*`, Gradle wrapper, app module or `AndroidManifest.xml`;
- `manage.py`, API/web server entry point, ASGI/WSGI entry point or renderer entry point;
- Dockerfile, deployment manifest, `.github/workflows` tree or CODEOWNERS file.

The two Python requirements files are explicitly proposal artefacts, not approved manifests or reproducible locks. This is a bounded tracked-tree observation; it does not prove that no unlisted private repository, local ignored artifact or external service exists. The owner reports their local clone is not shallow (`git rev-parse --is-shallow-repository` returned false); this assistant environment did not run that local command.

**Conclusion:** no application build/test command can truthfully be run from the observed tree. This is NOT RUN / NOT ESTABLISHED, not a failed application build and not a passing result.

## 4. Product and contract alignment

The current owner direction and traceability documents establish:
- One owner-operated KVR Studies academy, not a default multi-academy SaaS product.
- One website and one Android learner application using shared authoritative services.
- AP/TS competitive-exam focus, with first exam stream and first paid catalogue still owner decisions.
- Human-reviewed educational content, versioned question/question-key/marking-rule records and immutable published versions.
- Server-authoritative entitlement, attempt timing, submission and scoring.
- No arbitrary LLM-generated HTML/CSS/JS/Python execution in learner clients or rendering workers.
- Explicit user language choice; never infer language from device or location.
- First proof uses synthetic data and the learner journey: browse package → start/resume → save answer → submit → deterministic result.

The merged practice-attempt contract materially improves technical completeness: distinct start-key concurrency is separated from idempotency; replay fingerprints and atomic mutation/outcome persistence are explicit; answer revisions use compare-and-swap semantics; expiry is server-authoritative and exclusive; scoring requires exact arithmetic and evaluator provenance; object-level authorization and bounded resource use are explicit; WCAG timed-content and status-message provisions are included.

Still open in that contract: first exam stream, initial question types, active-attempt uniqueness policy, timed/untimed and accommodation policy, expiry scoring/result release, score floor/precision/rounding, accuracy denominator, privacy retention and security/accessibility target ratification.

## 5. Architecture options and recommendation

### 5.1 Backend and web application

| Option | Strengths | Costs / risks | Fit |
|---|---|---|---|
| **A. Django modular monolith + Django REST Framework + server-rendered web** | Integrated admin, authentication, permissions, ORM, migrations, forms and staff workflows; one Python backend; DRF API for Android; straightforward relational domain | More framework surface than a minimal API; Django/DRF versions must be pinned together; server-rendered UX may need selective enhancement | **Preferred proposal** for a solo owner-operated academy with substantial content/admin workflows |
| B. FastAPI + SQLAlchemy/Pydantic + separate web/admin | API-first, typed request/response models, async options, clean separation | Admin, staff workflows, authentication/permissions, editorial UI and web frontend require more assembly; more packages and integration seams | Viable if API-first complexity or measured throughput requirements justify the extra assembly |
| C. Separate Next.js web + FastAPI backend + native Android | Rich independent web interaction and frontend ecosystem | Three app layers/toolchains, duplicated validation/auth concerns, more deployment/build/review surface and higher solo maintenance burden | Defer until evidence requires it |

The proposal's own product constraints favour a maintainable modular monolith over distributed services. Django is the preferred candidate because KVR needs an owner-operated admin/editorial workflow as much as it needs an API. Django's official documentation recommends PostgreSQL for production and provides a built-in admin/auth foundation. Django REST Framework officially supports current Django series 5.2, 6.0 and 6.1 and Python 3.11–3.15.

**Recommended shape (proposed):**
- Django project with explicit modules/apps for identity/access, catalogue/content, attempts/results, import/editorial, commerce/entitlements and operations.
- Django templates for public/learner web pages initially; add a frontend framework only where a tested UX requirement warrants it.
- DRF as the versioned API boundary for Android and any future independent client.
- Keep business rules in domain/service functions, not duplicated in templates, API serializers or Android.
- Use the merged attempt contract as the API/service behavior source; do not implement a client-side scoring authority.

### 5.2 Framework and runtime version posture

As of the observation date:
- Django's official download page lists 6.1.4 as the latest release; 6.1 support ends December 2027. Django 5.2 is the LTS line with extended support through April 2028. Django 6.2 LTS is scheduled for April 2027, not yet a released version.
- Django REST Framework currently documents compatibility with Django 5.2, 6.0 and 6.1, and Python 3.11–3.15.
- Python 3.14 is in bug-fix support through October 2030; Python 3.13 is in security support through October 2029. Django 5.2.8+ supports Python 3.14.
- Therefore, **do not hardcode an exact Django/Python pin in this report**. Preferred candidate is Python 3.14 with a supported Django/DRF pair. Choose between Django 5.2 LTS now and waiting for Django 6.2 LTS based on the actual start date, DRF support and all selected dependency wheels. Avoid Django 6.1 for a long-lived greenfield deployment unless the planned upgrade to 6.2 is explicitly budgeted.

### 5.3 Database and background work

- PostgreSQL 18 and 19 are both officially supported. PostgreSQL 19.0 was released 19 November 2026; PostgreSQL 18 is a more mature release line and remains supported through November 2030. Prefer PostgreSQL 18 for the first production baseline unless the chosen host/extension set makes 19 materially better.
- Select the major/minor only after verifying the actual hosting provider, supported extensions, migration tooling, backup/restore, connection limits and upgrade policy.
- Start without Redis/Kafka. Use database transactions and a transactional outbox/job table for the small initial workload if background work is needed. Add a broker only after measured queue throughput, isolation or reliability needs justify its operations burden.
- Do not store generated PDFs/large render artefacts in relational rows. Choose object storage only after access-control, retention, cost, egress and backup review.

### 5.4 Android

- Native Kotlin + Jetpack Compose is the preferred Android candidate because the target is Android (no confirmed iOS requirement) and Android's own guidance is Compose-first.
- Google Play requires new standard apps and app updates to target Android 16 / API 36 or higher from 31 August 2026. Treat API 36+ as the minimum Play submission target, not a choice to postpone.
- Android 16 also changes large-screen orientation/resizability behavior for apps targeting API 36; preserve attempt state through activity recreation, resize, rotation, backgrounding and process death.
- Do not set `minSdk` from guesswork. Use KVR learner/device analytics or a representative AP/TS device survey, then test the selected device/API matrix.
- Android purchase flow is a separate owner/legal decision. Google Play Billing provides digital-content purchase APIs; the product owner must choose a compliant distribution/commerce model before implementation. No billing provider or consumption-only policy is selected here.

### 5.5 Web frontend

Prefer Django templates plus progressive enhancement for the first slice. A separate React/Next.js frontend is justified only if:
- SEO/public discovery requirements demand it;
- measured learner interaction complexity cannot be served well with progressive enhancement;
- the team can own two independent build/deploy pipelines;
- API auth/session, CSRF/CORS, accessibility, localization and observability contracts are specified.

Do not introduce a separate SPA solely because it is fashionable. KVR's differentiator is reliable exam delivery and content quality, not frontend framework choice.

## 6. Security, privacy, accessibility and compliance baseline

- ASVS 5.0.0 is the current stable OWASP application-security verification standard. Level 2 with risk-based Level 3 elevations remains a proposal, not an owner-approved compliance claim.
- The merged attempt contract already requires per-object authorization, safe idempotency replay, payload/rate/time limits, synthetic fixtures and restricted logging. These map to OWASP API1 Broken Object Level Authorization and API4 Unrestricted Resource Consumption.
- WCAG 2.2 AA remains proposed. Timed activities need an activity-specific SC 2.2.1 assessment; exam-player save/pending/error/submitted/result-ready status must be programmatically exposed (SC 4.1.3). Android additionally needs native TalkBack, switch/keyboard and Compose accessibility checks.
- Before real learner data: approve data inventory, purpose/legal basis, privacy notice, retention/deletion/export, age handling, support access and incident response with appropriate Indian legal review.
- Before payments: approve provider, signed webhook verification, idempotency, reconciliation, refunds/chargebacks, taxes and entitlement invariants.
- No security, privacy, WCAG or legal compliance claim is made by this report.

## 7. GitHub governance — current risk and available action

Live evidence:
- Active repository ruleset #30651503 is enforced for `~DEFAULT_BRANCH` only.
- It requires pull requests but **zero approving reviews**; it has **no named required status checks**.
- It blocks deletion and non-fast-forward updates; review-thread resolution is enabled.
- The bypass list contains deploy-key, repository-role and integration actors with `always` bypass. The connector reports the current identity can bypass.
- The research branch endpoint reports `protected=false`; the ruleset condition does not include that branch.
- The tracked research tree has no `.github/workflows` and no CODEOWNERS file.

Risk: the default branch has a PR gate but not an independent-approval gate or a working named CI gate. The active research integration branch is unprotected. Always-bypass entries weaken enforcement and need actor-by-actor owner review.

**Recommended owner settings work (not applied):**
1. Add a separate active ruleset covering the research branch: block deletion and force-push; require PR; require at least one approval from a distinct eligible reviewer; dismiss stale approvals after new commits; require review-thread resolution.
2. For main, require at least one approving review. Do not require a CI check until a real workflow exists and its exact check name is observed from a successful run.
3. Change broad `always` bypasses to `For pull requests only` where supported and appropriate; retain only documented emergency/automation bypasses with named owners and audit rationale.
4. Add CODEOWNERS only after actual maintainers/reviewers and path ownership are confirmed.
5. Build and test a read-only documentation-validation workflow on a non-production branch, then bind its observed check name to rulesets. Do not create a required-check placeholder.
6. Verify rule behavior with a safe test PR and document rollback before changing protections.

The available GitHub integration can read repository rulesets but does not expose a ruleset-write action in this session. No direct ruleset, permission, CODEOWNERS or CI change was made. A separate governance issue is opened for owner-operated settings work.

## 8. Incremental shipment plan

| Slice | Deliverable | Acceptance evidence | Gate |
|---|---|---|---|
| S0 | Approved technical baseline and decision ledger | Owner-approved ADRs; exact runtime/package/build choices; data/schema and renderer ownership; command map | Current; incomplete |
| S1 | Minimal reproducible application skeleton | Fresh-checkout setup; health endpoint/page; locked dependencies; format/lint/type/test/build; exact-SHA CI evidence | Requires S0 approvals |
| S2 | Identity and authorization | Web/mobile principal model; role matrix; object-level authorization tests; session/token expiry/revocation | Requires security design |
| S3 | Synthetic catalogue/content | One published package/test, immutable question versions, schema/import validation and access grant | Requires content/schema contract |
| S4 | Practice attempt vertical slice | AT-001…AT-042 mapped to executable tests; concurrency/fault-injection; independent scoring oracle; web E2E | Requires owner attempt/scoring policy |
| S5 | Android parity | Same server contract/fixtures; API 36+; process death/network/rotation/resume; TalkBack and device matrix | Requires Android stack approval |
| S6 | Paid catalogue and entitlements | Provider/legal approval; webhook verification; refund/reconciliation; entitlement security tests | Separate commerce gate |
| S7 | Rendering/publication | T5 evidence closure; separately authorized T6 Phase B; golden render/font/accessibility evidence | T5/T6 gates |
| S8 | Controlled launch | Privacy/security/accessibility review; restore/rollback drill; support runbook; SLO/alerts; owner release signoff | Human release gate |

**First shipment target:** S1 followed by S2–S4 with synthetic content. Do not implement payment, advanced analytics, multi-tenancy or the full rendering studio in the first slice.

## 9. Required owner decisions before S1

Issue #5 remains the decision tracker. The following decisions need explicit disposition before implementation:
1. Accept/reject the preferred backend direction (Django modular monolith + DRF) and server-rendered-first web approach.
2. Accept/reject native Kotlin + Compose for Android.
3. Select exact Python/Django/DRF versions after the chosen start date and compatibility matrix; select PostgreSQL major only after host/extension review.
4. Choose package manager/lock strategy and define dependency approval evidence.
5. Assign owners for schema/content versioning, rendering worker/assets, operations and release.
6. Choose first launch exam stream and question types.
7. Set active-attempt, timed/untimed, expiry, marking/rounding and result-release policies in the merged attempt contract.
8. Confirm minimum Android API/device support matrix and Play commerce model.
9. Ratify or revise WCAG 2.2 AA and ASVS 5.0.0 Level 2 / risk-based Level 3 targets.
10. Approve governance settings changes through GitHub owner/admin UI.

No exact technology pin, provider, paid service or production release is selected by this report.

## 10. Gate ledger

| Gate | Status | Evidence / reason |
|---|---|---|
| Canonical repository identity | COMPLETE | Owner-merged PR #9 |
| S0 source-tree inventory | PARTIALLY COMPLETE | Current GitHub tree audited; local clone state and external/private artefacts not independently verified |
| D-01 technical baseline | NOT COMPLETE | Exact web/API/Android stack, build commands and delivery/operations decisions remain open |
| PR #13 attempt contract | MERGED — SPEC ONLY | 42 acceptance scenarios; not executable test evidence |
| App build/test/CI | NOT ESTABLISHED | No app manifests, entry points or workflow tree |
| Governance hardening | NOT APPLIED | Requires owner/admin settings action; integration has no ruleset-write action |
| T5 | NOT COMPLETE | Exact dependency/transitive/native/font/licence/integrity evidence and decisions outstanding |
| T6 Phase A | AUTHORING PRESENT | Fixture files and manifest are present; not executed |
| T6 Phase B | BLOCKED | Exact authorization phrase and T5 evidence required |
| Production readiness | NOT ESTABLISHED | No deployed artifact, monitoring, backup/restore, security/accessibility signoff or release evidence |

## 11. Primary sources checked (2026-12-28)

### Repository / governance
- GitHub REST repository branches, compare, pull request and ruleset resources: https://docs.github.com/en/rest/branches/branches, https://docs.github.com/en/rest/commits/commits#compare-two-commits, https://docs.github.com/en/rest/repos/rules
- GitHub ruleset configuration and available rules: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository and https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets

### Application stack
- Django supported releases and support windows: https://www.djangoproject.com/download/
- Django installation/database/runtime compatibility: https://docs.djangoproject.com/en/6.1/faq/install/
- Django deployment checklist: https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/
- Django REST Framework supported Django/Python versions: https://www.django-rest-framework.org/
- FastAPI SQL database integration (illustrates its flexible, separately assembled persistence layer): https://fastapi.tiangolo.com/tutorial/sql-databases/
- Python version support lifecycle: https://devguide.python.org/versions/
- PostgreSQL versioning policy: https://www.postgresql.org/support/versioning/

### Android
- Jetpack Compose quick start: https://developer.android.com/develop/ui/compose/setup
- Android Compose-first direction: https://android-developers.googleblog.com/2026/05/android-ui-development-is-compose-first.html
- Google Play target API level requirement: https://support.google.com/googleplay/android-developer/answer/11926878
- Android 16 adaptive/resizability guidance: https://developer.android.com/develop/adaptive-apps/guides/app-orientation-aspect-ratio-resizability
- Google Play Billing architecture: https://developer.android.com/google/play/billing

### Security / accessibility / attempt contract
- OWASP ASVS 5.0.0: https://asvs.owasp.org/
- OWASP API Security Top 10 2023 API1 and API4: https://api-security.owasp.org/editions/2023/en/0xa1-broken-object-level-authorization/ and https://api-security.owasp.org/editions/2023/en/0xa4-unrestricted-resource-consumption/
- W3C WCAG 2.2: https://www.w3.org/TR/WCAG22/
- IETF RFC 9110 §9.2.2: https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2

## 12. Verification boundary and limitations

- Live GitHub refs, PR metadata, issue state, ruleset JSON, recursive tree and compare metadata were read.
- Repository skills used were read from `.agents/skills` on `main`: repository-discovery, source-control-governance, incremental-implementation, verification-loop, product-discovery, specification-contracts, security-privacy-review, research-source-verification, architecture-decisions, task-planning, tdd-implementation, accessibility-localization, dependency-evaluation, documentation-adr-maintenance and agentic-engineering-orchestrator.
- No local checkout was available in this assistant environment. No local Git status, shallow-clone check, build, tests, validator, dependency scan, renderer, schema validator, accessibility scanner, security scanner or app smoke test was executed.
- No app code, package manifest, lockfile, workflow, CODEOWNERS, ruleset, branch protection, permission, secret, environment, cloud resource, payment integration or deployment was changed.
- Historical skills-validator status remains historical FAIL (2/32); no fresh result is claimed.
- No tests or CI are claimed to pass. All acceptance scenarios remain future verification requirements.

**Disposition:** S0 remains open. Recommend owner review of the architecture direction and separate GitHub governance issue. Once those decisions are recorded, proceed to S1 only; do not create a broad scaffold or claim shipment readiness.
