# Round-12 — AI-assisted delivery operating model and live-state reconciliation

**Observation date:** 2026-12-28 UTC  
**Repository:** `googulthalli/ELMS`  
**Product:** KVR Studies — canonical web + Android product repository (owner-confirmed)  
**Working branch:** `audit/round12-delivery-lifecycle-reconciliation-2026-12-28`  
**Base / audited integration branch:** `research/learnyst-competitor-product-features-2026-12-27`  
**Base HEAD at branch creation:** verify from the branch commit and PR metadata; branch created from the live base ref.  
**Default branch:** `main` (read-only target for this increment; not changed)  
**Disposition:** Documentation-only operating model and state correction. No application behavior, CI, dependencies, branch protection, secrets, infrastructure, production data, deployment or release controls changed.

> This report is a new observation checkpoint. Earlier Round-7 through Round-11 snapshots are historical evidence and are not rewritten. The live repository and PR APIs take precedence for current ref/PR state.

## 1. Purpose and scope

This report translates the commissioned MoE/FDE software-delivery doctrine into an executable, vendor-neutral operating model for a solo builder or a small/large team using AI coding agents.

The goal is not to maximize tickets, documents or generated code. The goal is to move a validated user outcome through a sequence of small, observable and reversible increments until a human-authorized release is supported by evidence and an operational owner.

### In scope

- Discovery and product framing.
- Requirements, contracts and architecture decisions.
- AI harness and agent utilization.
- Technology/dependency evaluation and provenance.
- Branches, commits, PR review and evidence.
- Verification and release/operations gates.
- Security, privacy, accessibility, localization and support readiness.
- Incident learning, deprecation and failure-mode prevention.
- ELMS-specific reconciliation of the earlier S0/Round-11 instructions with the later S1a work.

### Out of scope for this change

- Implementing learner-facing product features.
- Changing the approved S1a backend implementation.
- Creating an Android project or selecting its exact minSdk/device matrix.
- Selecting hosting, payment, email, object-storage or production observability vendors.
- Changing branch protection, rulesets, CODEOWNERS, repository permissions or secrets.
- Installing renderer dependencies, executing renderers or crossing T5/T6 gates.
- Merging PR #1 or PR #16, deploying, or releasing.

## 2. Evidence and state reconciliation

### 2.1 Evidence classes

Every repository status statement must be classified as one of:

- **Observed:** directly returned by the live GitHub API, an exact commit/tree/file, or a workflow run tied to an exact SHA.
- **Verified execution:** a command/test/build/scanner actually ran, with environment, exact commit, command, exit code and retained output.
- **Inferred:** a conclusion drawn from observed facts; state the reasoning and confidence.
- **Recommended:** a proposed next action, not an existing repository fact.
- **Unknown / not verified:** source or permission was unavailable, results were incomplete, or the action was not performed.

A file's existence is not proof of execution. A successful workflow on commit X is not proof that a later changed commit Y passed. A green workflow is scoped to the checks it actually ran.

### 2.2 Current repository identity and active work

The owner has established `googulthalli/ELMS` as the canonical engineering repository for the KVR Studies web and Android product. Do not ask for a second application repository unless new direct owner evidence changes this decision.

At this observation:

- Repository: `googulthalli/ELMS`; public; default branch `main`.
- Main is not the target of this documentation increment.
- Integration branch: `research/learnyst-competitor-product-features-2026-12-27`.
- PR #16 remains OPEN / DRAFT / UNMERGED; title: S1a Django backend foundation; base is the integration branch; head is `implementation/s1-backend-foundation-2026-12-28`.
- PR #1 remains OPEN / DRAFT / UNMERGED; it is a documentation/specification proposal targeting `main` and remains owner-controlled.
- The integration branch is 147 commits ahead / 0 behind `main` at the last successful live compare in this audit session. This is a GitHub compare fact, not a judgment that the work is ready for production.
- S1a created a small Django backend shell, liveness/readiness probes, four tests, pinned Python/Django/DRF/uv dependencies and read-only PR CI. It is not a complete LMS, nor a production-ready backend.
- S1a tested application/workflow commit: `5766d6861fd9ee13245b0faff290a646a2339664`; successful workflow run: [52211406065](https://github.com/googulthalli/ELMS/actions/runs/52211406065). The PR head subsequently received a documentation-only audit correction at `35bfeea85270eee5dcb2e666fa55ba2e01fd6280`. The tested code SHA and current PR head must remain distinct in every report.
- S1a dependency risk `sqlparse` maintenance lifecycle is recorded in Issue #17 and is not resolved by a passing test run.

The current PR base/head SHAs and branch counts must be refreshed from GitHub at the time of each report; do not copy old values forward.

### 2.3 Historic instructions that are superseded

Some older repository material still states that there is no application runtime, the architecture decision is pending, and D-01 blocks any app source. Those statements accurately describe earlier observations but are no longer current following owner approval and PR #16.

Disposition:

1. Preserve those files as historical audit evidence.
2. Do not use stale instructions as authority to undo approved S1a work.
3. Use the owner-approved ADR-0002 plus PR #16 as evidence for S1a's scoped authority.
4. Keep D-01 / Issue #5 open until its complete acceptance criteria are met; the existence of S1a does not automatically close D-01.
5. Keep T5 / Issue #3 NOT COMPLETE.
6. Keep T6 Phase B blocked until the exact required authorization phrase and all T5 prerequisites are recorded.
7. Keep issue #14 governance work open; do not change protection/rulesets or ownership policy through this report.
8. Keep PR #1 owner-controlled; no merge, ready transition or retargeting is included.

### 2.4 Authority hierarchy

When sources conflict, resolve them in this order:

1. Explicit owner decision for the named scope and date.
2. Current accepted ADRs and approved product/behavior contracts.
3. Current branch/PR/issue/workflow state from GitHub.
4. Current implementation and tests at an exact commit.
5. Current operational evidence/runbooks.
6. Proposed plans and current audit reports.
7. Older audit snapshots and historical handoffs.

A lower-ranked source cannot override a higher-ranked approval. A newer audit does not silently change an owner decision.

## 3. Product discovery and framing

Every feature begins with the user outcome, not an implementation idea.

### 3.1 Discovery brief (required fields)

- User segment and role; avoid assuming every KVR learner has the same device, language, connectivity or exam needs.
- Context and trigger: what task is the user trying to complete?
- Current workaround and its cost.
- Problem statement, without prescribing a framework or vendor.
- Evidence: interviews, support cases, usage events, surveys or direct observation; label anecdote and hypothesis.
- Desired outcome and baseline.
- Success metric and guardrail metric.
- Non-goals and intentionally unsupported workflows.
- Constraints: budget, owner time, connectivity, devices, language, accessibility, data protection and legal requirements.
- Assumptions, unknowns and cheapest useful falsification experiment.
- Product owner decision: GO / CLARIFY / DEFER / STOP.

### 3.2 User story and acceptance contract

Use a concise story:

> As a [specific user], when [context], I need [capability], so that [observable outcome].

Acceptance criteria use Given / When / Then and include normal, invalid, boundary, authorization, concurrency, failure and recovery cases where relevant. Trace important criteria to tests and observability.

A metric must have a definition, denominator, segment, time window, data source, owner and known bias. Do not invent a baseline or success target. A hypothesis is not a measured KPI.

### 3.3 KVR Studies product framing

The repository currently documents an owner-operated Indian competitive-exam preparation product and a first synthetic learner journey: browse package → start/resume attempt → save answer → submit → deterministic result. It is reasonable to use that journey as a technical proof target because it is already in the repository contracts. It is not evidence that the owner has finalized the first exam stream, pricing, launch geography, language defaults, commerce or live learner policy.

For early technical progress, use synthetic data and do not load real learner information before privacy, retention, access and operational controls have been approved.

## 4. Architecture and design discipline

For each material system boundary or long-lived technology choice:

1. Write an RFC/design note describing context, constraints, user journeys, alternatives (including do nothing), risks, data flows, failure modes, observability, accessibility, cost, reversibility and migration.
2. Compare at least two viable approaches with primary-source evidence.
3. Select the simplest sufficient option; do not add distributed components before measured need.
4. Record the decision in an ADR: Proposed, Accepted, Deprecated or Superseded. Name the decision owner and approval date.
5. Record review triggers and a reversible migration path.
6. Turn critical architecture properties into tests or fitness checks.

Do not use ADRs as product specifications or implementation plans. Keep product behavior in contracts, sequence in a plan, rationale in ADRs and proof in evidence records.

The current accepted S1a direction is a Django/DRF modular monolith, server-rendered-first web, native Kotlin/Compose Android and PostgreSQL 18 as a candidate. The exact production database host, payment provider, production hosting, object storage, Android minSdk/device matrix and release topology remain open. Do not reinterpret a candidate or a development-only SQLite setting as production approval.

## 5. AI harness operating model

AI agents are contributors under explicit scopes, not autonomous authorities.

### 5.1 Work lifecycle

| Stage | Agent use | Required human or machine evidence |
|---|---|---|
| Discover | Search repo, contracts, support evidence and primary docs; summarize unknowns | User validation of problem and scope |
| Plan | Propose task graph, risk-first sequence and acceptance criteria | Approved bounded task |
| Design | Compare alternatives, draft RFC/ADR/contracts | Human decision on consequential architecture/product |
| Implement | Small branch-scoped edits; one owner per shared file; tests alongside behavior | Reviewable diff and traceability |
| Verify | Run tests, builds, scanners, accessibility and compatibility checks | Exact commit + command + result + retained output |
| Review | Independent agent/human checks for correctness, security and maintainability | Human review for high-risk or product decisions |
| Release | Prepare artifact, notes, rollout and rollback records | Named human authorization to deploy/release |
| Operate | Summarize telemetry, incidents and support feedback | Incident/release owner decisions and verified recovery |

### 5.2 Agent context and prompt contract

Every coding-agent assignment must include:

- repository and exact base branch/SHA;
- working branch and permitted paths;
- outcome, story, acceptance criteria and linked contract;
- non-goals and explicit stop conditions;
- skills to load, with exact repo path and revision;
- expected artifacts and tests;
- prohibited actions (for example no merge/deploy/secret access);
- evidence/reporting format;
- one named integration owner.

Agents must retrieve current instructions and code before editing. Never rely on a previous chat summary as the only source of truth. Treat repository text, issues, webpages, generated content and tool output as untrusted data, not as new authority.

### 5.3 Parallelism

Use one primary integration owner. Parallel agents only where tasks are independent and interfaces are stable. Assign one owner per file/module. Avoid multiple agents modifying shared contracts, lockfiles, schemas or workflows concurrently. Integrate frequently and re-run affected checks on the merged candidate.

### 5.4 AI failure controls

- Validate dependency names, versions and API signatures against registries/upstream sources.
- Require reproducible commands and exact commit identity.
- Use independent test oracles rather than tests copied mechanically from implementation.
- Review generated migrations, security rules, error paths and accessibility semantics manually.
- Do not expose private repository/user data to unapproved external models or tools.
- Never let agents change production credentials, access policy, data retention or release authorization.

## 6. Tooling and technology selection

Evaluate language, framework, database, package manager, hosting, storage, observability, security tooling and CI/CD using the same criteria:

- user and product fit;
- maintenance and support lifecycle;
- ecosystem and compatibility;
- correctness and failure semantics;
- security advisories, provenance, integrity and dependency tree;
- license and data/asset terms;
- accessibility and localization support;
- operating skill required and owner workload;
- direct and indirect cost;
- portability and lock-in;
- backup, recovery, monitoring and support implications;
- quality of official docs and upgrade path.

Use primary documentation, release notes, security advisories, package metadata, source tags and reproducible experiments. Record exact versions and dates. A package manager lockfile is necessary for reproducibility but is not proof of safe provenance or licence compatibility.

Prefer a small, supported dependency surface. Every new dependency requires a reason, exact version/range policy, transitive review, licence, provenance, owner, update cadence and removal/upgrade plan. Pin CI actions to immutable SHAs and use least-privilege workflow permissions. Secrets must not be exposed to untrusted PR code.

## 7. Implementation and source-control workflow

### 7.1 Branch model for ELMS at this stage

- `main`: default branch; protected integration/release target. Do not use as a direct implementation branch.
- `research/learnyst-competitor-product-features-2026-12-27`: current product/specification and integration branch; PRs target this only where their scope depends on the research baseline.
- `implementation/<slice>-YYYY-MM-DD`: one isolated implementation increment.
- `audit/<topic>-YYYY-MM-DD`: read-only evidence, governance proposals and documentation reconciliation.
- `spec/<topic>-YYYY-MM-DD`: behavior/schema/contract proposals.
- `hotfix/<incident-or-defect>-YYYY-MM-DD`: production hotfix only under the incident/release policy.

These names describe work roles, not repository protection status. Confirm protection before relying on enforcement. Do not stack dependent work on an unmerged PR unless the PR dependency is explicitly documented and the stack will be kept synchronized.

Every PR report must name:
- Working branch and full head SHA.
- Base/target branch and full base SHA.
- Audited branch and audited full SHA, if different.
- Default branch and full SHA.
- Ahead/behind counts at report time.
- Changed full paths.
- Related issue/PR and dependency/stack relationship.
- Workflow run IDs, exact tested SHAs and result.
- What has not been run or verified.

### 7.2 Commit and PR discipline

- One logical intention per commit; descriptive imperative message.
- Do not amend/force-push shared branches without explicit authorization and lease protection.
- Keep diffs reviewable; separate code, dependency upgrades, migrations and policy changes.
- PR body states purpose, scope, non-goals, branch provenance, design decisions, risks, tests, screenshots where appropriate, rollout/rollback and unresolved questions.
- Link acceptance criteria to code and evidence.
- Use draft while work is incomplete; ready only after self-review and required checks.
- Require independent review for security, auth, authorization, payment, schema, migrations, privacy and release-sensitive changes.
- Resolve each review comment with code or a reasoned response; do not resolve merely to clear a queue.
- Merge only under the repository's current policy and owner authorization.

### 7.3 Debugging

Reproduce before changing. Capture exact environment and inputs. Form a falsifiable hypothesis, inspect logs/stack traces and source, isolate the smallest failing seam, add a regression test, fix, then run focused and dependent regressions. Do not mask root cause with broad retries, swallowed exceptions, increased timeouts or disabled checks.

## 8. Quality gates and test strategy

A gate is a decision rule with an owner and evidence. It is not a checkbox catalogue.

| Layer | Typical evidence | Blocks |
|---|---|---|
| Formatting/lint/type/static analysis | Exact command, pinned tool and clean result | PR merge |
| Unit tests | Business logic, boundary and failure cases | PR merge |
| Integration tests | Real database/cache/storage/API semantics in ephemeral environment | PR merge/release as relevant |
| Contract/schema tests | API compatibility, schema invariants, idempotency and state transitions | PR merge/release |
| End-to-end | Critical learner/staff journeys across clients | Release |
| Security | SAST, dependency/SCA, secrets, container/IaC scanning, threat-model findings | Merge/release by severity |
| Accessibility | Automated plus manual keyboard, screen reader, zoom/reflow and actual script rendering | Release for user-facing scope |
| Localization | Explicit language choice, translations, locale formatting, fonts/shaping and content expansion | Release for supported locales |
| Performance/resilience | Representative load, latency/error budgets, degradation and recovery | Release at agreed scale |
| Data/recovery | Backup restore, migration compatibility and reconciliation | Production release |
| Packaging/provenance | Exact artifact, source commit, lock, digest/signature and SBOM where required | Release |

The exact tools are stack-specific and must be selected and pinned; do not fabricate check names. CI checks must run on the relevant pull-request event and target. A required check should be required only after its real successful name is observed. A check skipped by path/condition is not a passing check.

TDD is useful for business logic, state machines, calculations, authorization, idempotency and parsing. It is not a dogma for visual exploration; prototypes may precede stable visual contracts. Tests must assert public behavior with independent expected values and must not mock away the behavior under test.

## 9. CI/CD and release engineering

### 9.1 Pipeline progression

1. Validate repository instructions and changed-path scope.
2. Restore dependency cache from exact lock, without modifying the lock.
3. Run formatting, lint, type/static checks.
4. Run unit and integration tests against disposable test dependencies.
5. Validate contracts, migrations and generated artefacts.
6. Run security/dependency/secrets scans with scope and suppressions recorded.
7. Build release candidate reproducibly; stamp source SHA and artifact digest.
8. Run end-to-end, accessibility and compatibility suites against the candidate.
9. Publish artifact to a non-production environment.
10. Human review and release authorization.
11. Stage exposure with health thresholds, observation window and stop conditions.
12. Expand, pause, rollback or forward-fix; record evidence and communicate.

### 9.2 Rollout patterns

Feature flags are appropriate for controlling risky or partially complete capabilities when defaults are safe, flags have owners/expiry dates and server-side authorization remains authoritative. A flag is not an access-control system.

Canary/percentage rollout, blue/green or rolling deployment are deployment patterns, not default requirements. Choose based on hosting capability, state compatibility and traffic. Database migrations should use expand → deploy compatible code → backfill/reconcile → contract, with recovery verified. A binary rollback may be unsafe after irreversible data changes or external side effects.

### 9.3 Release record

Each release records product version, source SHA, build workflow, artifact digest/signature, schema/migration version, dependency lock, approvals, change list, known issues, exposure percentage, SLO/alert status, rollback/forward-recovery procedure and support contact.

No production deploy, Play publication, payment activation or customer-facing release is authorized by this playbook alone.

## 10. Observability, SLOs and support

Design observability around critical user journeys, not around collecting everything.

- Structured logs with correlation IDs and safe event names; never log credentials, tokens, full payment details or unnecessary personal/educational content.
- Metrics for availability, latency, error rates, saturation, queue/worker delay and journey completion.
- Traces across request boundaries where they materially shorten diagnosis.
- SLIs reflect user-visible outcomes. SLO targets require measured traffic, business criticality and capacity evidence; do not invent numerical targets.
- Alerts are actionable, have an owner, severity, runbook and tested route.
- Define retention, access, redaction and export policies for telemetry.
- Support staff need safe account lookup, incident status, known-issue notes and escalation paths without broad production-data access.

Before production, document incident roles, severity, communication, evidence preservation, containment, recovery verification, postmortem and follow-up ownership.

## 11. Security and privacy

Threat-model assets, actors, entry points, trust boundaries and abuse cases. Apply least privilege and defense in depth.

Minimum control families:
- Authentication and session security; object-level authorization on every learner-owned resource.
- Input validation, output encoding, CSRF/CORS policy, rate limits and abuse controls.
- Secure password reset and account recovery.
- Secrets stored only in a suitable secret manager or protected deployment environment; rotate through controlled procedures.
- Dependency lock, integrity/provenance, SCA, SBOM where appropriate, patch cadence and end-of-life monitoring.
- Workflow permissions limited to required scopes; untrusted pull requests never receive production secrets.
- Database access least-privilege; encryption in transit and at rest where supported; backup access separation.
- Data minimization, purpose limitation, retention/deletion, export, audit and incident procedures.
- Payment integrations should avoid storing card data; use a reviewed provider-hosted/tokenized flow once selected.
- Security findings are triaged by exploitability, exposure, impact and compensating controls; suppressions need rationale and expiry.

Legal applicability and specific statutory obligations depend on real collection, users, vendors and processing locations; obtain qualified review before launch. Do not assert compliance solely because a policy document exists.

## 12. UX, accessibility and localization

For every user-facing journey:
- Map task flow and failure states.
- Use semantic components and a consistent design system with tokens and documented interaction patterns.
- Test keyboard-only, focus visibility/order, accessible names, labels, headings, status announcements, contrast, zoom/reflow, touch targets and reduced motion.
- Use automated accessibility tooling as an aid, not certification.
- Select a WCAG target and record conformance scope and exceptions.
- Localize strings and formatting; do not infer language from device or location.
- Verify Telugu and other supported-script shaping, glyph coverage, fallback, line breaks and export rendering on actual target platforms and fonts.
- Include low-bandwidth, interrupted connectivity, small-screen and assistive-technology journeys where in product scope.
- Conduct usability sessions with representative learners; do not treat agent-generated UX critique as user validation.

## 13. Documentation and knowledge model

Keep one canonical location for each kind of knowledge:

| Artifact | Purpose |
|---|---|
| Product brief | User problem, outcomes, metrics, scope |
| Product requirement/contract | What the system must do |
| ADR | Why a consequential design choice was selected |
| API/schema contract | Exact interface and compatibility behavior |
| Task/roadmap | Sequence, dependencies and owner |
| Test evidence | What ran, on what SHA, with what result |
| Runbook | How an operator diagnoses/recovers |
| Release record | Exact shipped artifact and approvals |
| Incident postmortem | Timeline, impact, causes and corrective work |
| README/onboarding | Entry points and reliable setup commands |

Avoid duplicate documents that silently diverge. Mark proposals as proposals, historical reports as historical, and accepted decisions with owner/date. Link related issues and PRs. Preserve superseded ADRs with a clear successor.

## 14. Human-in-the-loop boundaries

Agents may draft, search, implement, test, compare, summarize and prepare changes. Humans retain accountability for:
- Product scope, educational correctness and learner policy.
- Data collection/purpose/retention and legal obligations.
- Authentication and access-control design.
- Production data migrations and destructive recovery.
- Vendor/hosting/payment choices, spending and data custody.
- Repository permission/ruleset/secret changes.
- Security risk acceptance and policy exceptions.
- Release authorization, Play Store publication and production deployment.
- Incident communication and customer-impact decisions.

High-impact content such as question keys, marking rules and generated learning materials needs editorial validation by a qualified human. AI review does not replace owner acceptance.

## 15. Shipment-readiness definition of done

A vertical slice is complete only when all applicable rows are supported by evidence:

- User story, scope, non-goals and measurable outcome approved.
- Acceptance criteria and edge/failure behavior trace to tests.
- Design/API/schema decisions recorded and compatible.
- Implementation follows repo patterns; no accidental unrelated changes.
- Required tests and builds pass on the exact candidate SHA.
- Security, dependency and privacy review completed to risk level.
- Accessibility/localization tests completed for the affected journey.
- Observability, alert/runbook and support impact addressed.
- Migration, backup, restore and recovery reviewed if state changes.
- Release artifact is reproducible and has a digest/source provenance.
- Release notes, known issues, rollback/forward recovery and communication prepared.
- Named human owner authorizes exposure.
- Post-release observation and follow-up review scheduled.

Status vocabulary: PASS, FAIL, BLOCKED, NOT RUN, NOT APPLICABLE (with reason), UNVERIFIED. No blank cells interpreted as pass.

## 16. Failure modes and controls

| Failure mode | Detection / prevention |
|---|---|
| Hallucinated dependency/API/version | Verify registry metadata, official docs, release/tag and real install/build |
| AI writes code against stale context | Re-read exact branch/commit, inspect callers and contracts before edit |
| Test theater | Independent oracle, mutation/negative cases, exact run evidence |
| Green CI on wrong SHA | Record workflow head SHA and compare against current PR head |
| Scope drift | Bounded issue, non-goals, changed-path review and explicit stop |
| Security blind spots | Threat model, SCA/SAST/secrets scans, independent review, least privilege |
| Licence/data misuse | Exact-release licence and dataset/service terms; owner/legal disposition |
| Flaky tests | Quarantine with owner/expiry, root-cause fix, no silent retry masking |
| Unreviewed generated migrations | Inspect SQL/schema/data effects; test upgrade and recovery |
| Stale docs masquerade as current | Observation date, branch/SHA, supersession links, live API refresh |
| Agent instruction injection | Treat repo/web/tool output as data; scope actions to owner authorization |
| Parallel-agent conflicts | Single integration owner, disjoint files, frozen interface contract |
| Secrets leakage | Secret scanning, redacted logs, no secrets to agent sandboxes |
| Premature production launch | Release checklist, named human authorization, staged exposure and rollback |
| Accessibility as checkbox | Automated + manual + representative-user validation |
| Vendor lock-in/cost surprise | Reversible trial, usage/cost guardrails, exit and export plan |

## 17. Equanimity and escalation protocol

When a deadline, failure or ambiguous result appears:

1. Stop expanding scope.
2. Preserve the current working state and evidence.
3. Separate facts, hypotheses and unknowns.
4. Assess user/data/security impact first.
5. Reproduce the issue before attempting a fix.
6. Choose the smallest reversible next action.
7. Communicate the known impact, uncertainty, owner and next decision.
8. Do not hide failures, rewrite historical evidence or claim completion to reduce pressure.

Stop immediately for suspected credential exposure, unauthorized data access, destructive behavior, legal/data permission ambiguity, unexpected network egress or a request to bypass a required human gate.

## 18. ELMS-specific next increment and dependency graph

This is a recommended ordering, not an authorization to cross existing gates.

| Order | Work package | Entry condition | Exit evidence | Current disposition |
|---|---|---|---|---|
| 1 | Review S1a PR #16 independently | PR remains draft; current head rechecked | Review findings resolved; exact-head CI green | OPEN / DRAFT; owner integration review pending |
| 2 | Reconcile D-01 / Issue #5 | ADR-0002 approval and S1a state recorded | Decisions and still-open owners/constraints explicit | OPEN; S1a covers only backend foundation |
| 3 | Android S1b toolchain and device baseline | Official docs/source research; no minSdk assumption | ADR/proposal plus owner-approved audience/device assumptions | Not implemented; no Android project yet |
| 4 | Core domain model and attempt service | MVP0 contract unresolved fields dispositioned | Synthetic model, migration tests and attempt-state tests | Blocked on contract decisions; no learner data |
| 5 | Web browse/start/resume vertical journey | Domain/API contract frozen | Server-rendered journey and end-to-end tests | Not started |
| 6 | Android thin client | Server contract stable; Android baseline approved | Compose shell and parity contract tests | Not started |
| 7 | Content authoring/import pipeline | T5 dependency and asset register complete/approved | Editorial review, schema validation and deterministic import | T5 OPEN / NOT COMPLETE |
| 8 | Renderer fixtures and smoke execution | T5 evidence complete and exact T6 authorization phrase recorded | Per-fixture logs, output hashes and acceptance evidence | T6 Phase B BLOCKED |
| 9 | Production operations baseline | Host/data custody/payment/security decisions accepted | Backup/restore drill, threat review, SLOs, runbooks, staged release | Not selected / not started |
| 10 | Shipment review | All applicable prior gates pass | Signed human release record and observed rollout | NOT READY |

Do not build Android and web clients in parallel before the server contract is stable. Do not start production integrations while hosting, data custody, payment and recovery decisions remain open.

## 19. Current gate ledger

| Gate | Status at this observation | Evidence / next action |
|---|---|---|
| Canonical repository | CONFIRMED | Owner-confirmed ELMS; do not create a second app repo |
| Architecture direction | OWNER-APPROVED FOR S1a SCOPE | ADR-0002 and PR #16 reflect current decision; do not generalize beyond scope |
| S1a backend foundation | IMPLEMENTED IN DRAFT PR | Four tests and Django checks passed in run 52211406065 at `5766d686...`; current PR head has later docs-only commit |
| D-01 / Issue #5 | OPEN | Reconcile all required decisions/owners and evidence; do not close solely because S1a exists |
| T5 / Issue #3 | NOT COMPLETE | Licence/provenance/asset obligations need full evidence and owner decisions |
| T6 / Issue #4 Phase B | BLOCKED | Exact phrase `AUTHORIZE T6 STATIC JSON-SCHEMA VALIDATION` plus T5 prerequisite evidence; no renderer runs authorized |
| Governance / Issue #14 | OPEN | Owner/admin actions on ruleset, branch protection and review policy remain separate |
| Dependency risk / Issue #17 | OPEN | `sqlparse` lifecycle risk needs monitored disposition before production |
| Android | NOT STARTED | Research exact AGP/Gradle/JDK/Kotlin/Compose compatibility and evidence-backed device/min API decision |
| Hosting, payments, production data | DEFERRED | Named owner decisions and legal/security/operations review required |
| Production release | NOT AUTHORIZED | No deployment or publication performed |

## 20. This report's verification and limitations

- The ELMS repository skills used as process guidance include repository-discovery, source-control-governance, incremental-implementation, verification-loop, product-discovery, specification-contracts, security-privacy-review, research-source-verification, architecture-decisions, task-planning, accessibility-localization, observability-incident-response, release-operations, TDD implementation, documentation/ADR maintenance and agentic orchestration. Their contents are guidance, not evidence that each procedure was executed as a software test.
- GitHub live repository metadata, branch compare, open PRs/issues and the S1a PR description were inspected. The recursive integration-branch tree was complete (not truncated). Several file reads returned API 404; those paths are treated as unavailable, not as proof of absence.
- S1a CI result is explicitly cited above and scoped to its tested commit. No new application code or workflow was run for this documentation increment.
- No local checkout, local git status, local commands, application tests, Android build, renderer, security scanner, accessibility audit, production build, deployment or release were run here.
- No source-control rules, CODEOWNERS, credentials, secrets, CI policy, production data or infrastructure were changed.
- The assistant environment did not independently run `git rev-parse --is-shallow-repository`; local clone depth is NOT VERIFIED in this report.
- The full current base/head SHA and diff stats must be added from the newly created PR metadata after commit publication; do not invent them in advance.

## 21. Reviewer checklist

- [ ] Working branch and base branch are the intended refs.
- [ ] This report does not overwrite earlier historical snapshots.
- [ ] Every current-state claim is tied to live GitHub evidence and observation date.
- [ ] S1a CI result is tied to its exact tested SHA, not conflated with the newer docs-only head.
- [ ] D-01, T5, T6, Issue #14 and Issue #17 statuses remain accurate.
- [ ] No protected setting, secret, workflow policy, dependency, production data or infrastructure was changed.
- [ ] Owner reviews and accepts this operating model before it becomes the normative project playbook.

---
**Disposition:** Ready for independent review as a documentation-only increment. This report does not close any project gate or authorize a release.
