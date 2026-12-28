# KVR Proposed Stack, Toolchains, Design and Quality Candidates

**Version:** 1.1  
**Date:** date unverified  
**Status:** DRAFT · PROPOSED · NOT APPROVED · NOTHING INSTALLED OR EXECUTED  
**Baseline tracker:** Issue #5 — owner-merged PR #9 confirms ELMS as the canonical KVR Studies web + Android repository; the S0 technical implementation/runtime baseline remains open.  
**Authority:** Owner direction / MVP 0 controls the initial release. This document is a technical proposal only.

## 1. Decision posture

This proposal separates three different questions:
1. What the KVR product must do (owner direction and product requirements).
2. What engineering capabilities and evidence are needed to ship it (design, tests, security, operations and release).
3. Which concrete technologies can implement those capabilities in the actual application repository.

Only the first two can be specified substantially now. Final framework, runtime, database major, lockfiles, CI, cloud and Android implementation choices require issue #5 and owner review.

**Default architecture principle:** favour a modular monolith with explicit module boundaries and a shared backend. Do not introduce microservices, Kubernetes, Kafka, a service mesh, Redis, a separate CRM or a large distributed task platform without a measured requirement.

## 2. Track A — P0 content and rendering pipeline candidates

| Layer | Candidate / status | Evidence and constraint |
|---|---|---|
| Python worker | Python >=3.11; 3.12 is a candidate, not selected | Matplotlib 3.11.2 declares Python >=3.11. Confirm exact minor/patch, OS, architecture and target wheels after issue #5. |
| Math | KaTeX 0.19.4 | Exact source tag/package metadata and 27 Dec 2026 changelog verified; MIT source licence. npm registry tarball integrity and bundled-font licences remain open T5 items. |
| Node runtime | **Node 20 withdrawn.** Node 26 Active LTS candidate; Node 24/22 Maintenance LTS on 28 Dec 2026 | KaTeX v0.19.4 declares Commander ^15.0.0; Commander 15 is ESM-only and requires Node >=22.12.0. Select only after verifying the actual CLI path, package manager, bundler and host runtime. |
| Charts | Matplotlib 3.11.2 | Exact release/tag, PyPI source digest and provenance recorded in T5. The nine direct runtime dependencies and target wheel are not yet pinned/approved. |
| Diagrams | KVR-controlled SVG primitive renderer | Required P0 capability but no implementation source has been identified in ELMS. Do not treat the contract or fixtures as a renderer implementation. |
| Validation | JSON Schema Draft 2020-12 + jsonschema candidate | Authoring and execution are distinct. T6 issue #4 now requests owner authorization for one isolated static validation check. No install or execution yet. |
| Assets | Private object storage + static content-hash assets | Provider, retention, access policy, egress and backup must be compared. No provider selected. |

### Track A safeguards

- Render only during content import/review/publication preparation; serve immutable cached assets on the learner path.
- No remote assets, paid rendering APIs or network map tiles in P0 fixture/rendering scope.
- Keep authored TeX, semantic markup and typed visual specifications immutable; generated output is derived/cacheable data.
- Do not assume KaTeX's MIT code licence clears every bundled font file.
- Do not pin Matplotlib transitive dependencies until exact releases, licences, digests and target-platform compatibility are evidenced.

## 3. Track B — application stack candidates (NOT DECISIONS)

| Concern | Primary candidate | Alternative / decision test |
|---|---|---|
| Backend | FastAPI + SQLAlchemy + Pydantic | Django/DRF may be preferable if owner/admin workflows, built-in admin, staff familiarity and integrated operations dominate. Inspect the actual app repo before selection. |
| Architecture | Modular monolith; domain modules and explicit service boundaries | Split services only with measured independent scaling, ownership or isolation needs. |
| Database | PostgreSQL; major version TBD | PostgreSQL 16 remains supported; PostgreSQL 19.0 is supported as of 28 Dec 2026. Compare host availability, extensions, backup/restore, migration tooling and upgrade maturity before pinning. |
| Cache/queue | Start without a separate service if volume permits; use a database-backed job/outbox pattern or host task service where appropriate | Redis only if cache/queue throughput or worker isolation justifies it. Redis 8 offers AGPLv3, RSALv2 or SSPLv1; licence and managed-service terms require explicit review. |
| Web | React/Next.js with TypeScript is a candidate | Compare SEO/SSR needs, existing repository conventions, bundle size, accessibility and owner maintenance capacity. A simpler server-rendered app may be lower-cost. |
| Android | Kotlin + Jetpack Compose is a candidate | Compare existing project, device matrix, team capacity and shared-client requirements. Consumption-only / Play Billing decision must be reviewed against current Play policy before implementation. |
| Data validation | Pydantic/domain validation + JSON Schema at external boundaries | Ensure schema versioning and server-side validation; never trust client-side checks. |
| Asset delivery | Private object storage with short-lived signed access where needed | CDN only after privacy, cost, caching, invalidation and access-control design. |
| Search | PostgreSQL text search first | Dedicated search only if relevance/scale demonstrates need. |
| Background work | Simple bounded batch worker and explicit job state | Add queue broker only when operational needs justify dependency and maintenance. |

## 4. UX/UI design and product-design tool candidates

The following are capabilities to deliver before UI implementation, not a mandate to use one particular design vendor.

| Capability | Candidate tools | Required output |
|---|---|---|
| Information architecture and user flows | Mermaid, Excalidraw, FigJam | Sitemap, journey maps, state transitions and error/recovery paths for learner and operator roles. |
| Wireframes and prototypes | Penpot (open-source candidate), Figma (if already available/licensed) | Low- and high-fidelity prototypes for catalogue, checkout, exam player, result/revision, import/editor and admin workflows. |
| Design tokens and system | Version-controlled tokens; chosen component system | Colour, typography, spacing, layout, motion, responsive breakpoints, focus and component state rules. |
| Component workbench | Storybook or framework-native equivalent | Documented components, variants, accessibility states and examples. |
| UX research | Moderated sessions, task observation, structured feedback | Evidence for task completion, error rate, time-on-task and comprehension; do not infer usability from visual approval alone. |
| Content design | Plain-language copy review and bilingual content review | Labels, instructions, validation, privacy/consent, purchase terms and exam error messages. |

Minimum design deliverables: IA, screen inventory, P0 journey flows, wireframes, prototypes, responsive rules, reusable component catalogue, empty/loading/error/offline/retry/locked/expired states, Telugu/English examples and an owner-reviewed design handoff. No design tool is selected.

## 5. Testing and quality tool candidates

Exact selection depends on the actual frontend/backend/Android stack. These are candidates only; none is approved or installed by this document.

| Test layer | Candidate tools / method | KVR-specific acceptance focus |
|---|---|---|
| Python unit/integration | pytest, coverage.py | Domain rules, rendering adapters, import pipeline, entitlement and scoring logic. |
| Property/fuzz testing | Hypothesis; format-specific fuzz cases | Boundary values, parser resilience, Unicode, time/marks, malformed imports and idempotency. |
| API tests | HTTPX; schema-driven contract testing such as Schemathesis | Authz, object-level access, webhook verification, duplicate callbacks and API contract drift. |
| Frontend unit/component | Vitest, React Testing Library, MSW (if React is selected) | Component states, validation, keyboard interaction and mocked failure responses. |
| Browser E2E | Playwright | Learner discovery → purchase/enrolment → test → result → revision; admin import → correct → reverify → commit. |
| Visual regression | Playwright screenshots and controlled image diffs | Responsive layout, equation/diagram rendering, font fallback and unintended visual drift. |
| Android | JUnit, Espresso, Compose UI testing, Robolectric where appropriate | Process death, foreground/background, network loss, rotation, accessibility and app update during attempt. |
| Accessibility | axe-core, Lighthouse/Pa11y plus manual checks | WCAG 2.2 AA candidate target; screen readers, keyboard-only exam completion, zoom, contrast and focus. |
| Security | OWASP ASVS 5.0.0 as candidate control catalogue; Semgrep, Bandit, dependency/SCA scan, secret scan and DAST candidates | Threat model, IDOR, answer-key leakage, upload security, SSRF/XSS, privilege escalation, payment webhook and export access. |
| Performance/load | k6 or Locust | Agreed peak concurrency, autosave latency, submit correctness, result throughput and resource limits. |
| Reliability/fault injection | Deterministic network/process fault scenarios | No lost answers; safe resume; one final submission; server-authoritative time; reproducible scoring. |
| Recovery | Backup/restore rehearsal and data reconciliation | Preserve orders, grants, attempts, answers, result snapshots and audit records. |
| Rendering | JSON Schema + offline fixtures, generated-output inspection, PDF/font checks | Non-empty output, bounds, correct labels/units/CRS/date semantics, Telugu shaping and web/Android parity. |

### Quality policy

- Passing unit tests is not a substitute for critical-path end-to-end evidence.
- A fixture file is not a test result. A written test plan is not a passing execution.
- No production learner data in test fixtures.
- No answer-key, payment, refund, entitlement or audit test may be weakened to get a green result.
- Record command, environment, tool version, exit code, test counts, artefact hash and known gaps.
- Automated accessibility/security scanners supplement, not replace, manual expert review.

## 6. Developer toolchain candidates

| Area | Candidate policy | Decision state |
|---|---|---|
| Python runtime/build | pyproject.toml plus uv lock, or pip-tools with fully resolved hashed output | Choose one after issue #5; do not maintain both. |
| Python style/type | Ruff lint + Ruff format (or Black + Ruff with non-overlapping duties); mypy/pyright candidate | No duplication of formatter authority. |
| Python tests | pytest + coverage; Hypothesis candidate | Exact versions and licence evidence required before pin/install. |
| Node | Active/Maintenance LTS only; npm or pnpm with one lockfile | Node 20 withdrawn. Node 26/24/22 candidates subject to host/tool compatibility. |
| Android | Official Gradle wrapper, version catalogue, pinned JDK/AGP/Kotlin/Compose versions | Requires actual Android project and supported API/device decision. |
| Git hooks | pre-commit optional | Do not let hooks replace CI/review evidence. |
| CI | GitHub Actions candidate | Deferred; no workflow changes until owner authorization and app repo discovery. |
| Supply chain | Lockfiles, digests, provenance review, SBOM and dependency update review | Policy to be set in the application repository. |

Do not invent pins in ELMS. The Python requirements files below are proposal artefacts only, not installable production locks.

## 7. Security, privacy, accessibility and legal verification baselines

- **Accessibility:** WCAG 2.2 Level AA is the recommended evaluation target for web UI, with manual assistive-technology checks. Android requires platform-specific accessibility checks in addition to web criteria.
- **Application security:** OWASP ASVS 5.0.0 is a candidate verification catalogue. Map applicable controls to actual architecture and risk; do not claim certification merely by referencing it.
- **Privacy:** define data inventory, purpose/legal basis, notices/choices, age handling, retention, access/erasure, export and breach response with Indian legal review before launch.
- **Payment integrity:** verify signed provider webhooks, idempotency, settlement reconciliation, refunds/chargebacks and server-side entitlement decisions.
- **Content protection:** make truthful deterrence claims; no screenshot/DRM control can guarantee that capture is impossible.
- **Secrets and logs:** do not commit secrets; separate security logs from business audit trails; redact tokens/PII and limit retention.

## 8. Operations, hosting and release candidates

- Start with a single documented development/staging/production topology appropriate to actual hosting. Do not equate a free-tier offer with a production SLA.
- Define SLOs only after a workload baseline; owner must approve uptime, latency, error, support and recovery targets.
- Define RPO/RTO, backup frequency, restore rehearsal, database migration/rollback and incident severity/communications.
- Use structured logs, actionable metrics and traces with correlation IDs. Evaluate OpenTelemetry-compatible instrumentation; choose a collector/backend only after data/privacy and cost review.
- Release gate: owner acceptance, independent review for exam/payment/security changes, reproducible build, artifact identity, migration plan, support/runbook, staged rollout and rollback/forward-recovery procedure.
- Feature flags and staged rollouts are candidates; no CI, deployment, cloud or production configuration changes are authorised now.

## 9. Requirements files and their limitations

- requirements-p0.txt records the evidence-backed Matplotlib 3.11.2 candidate. Its nine direct dependencies remain unpinned; therefore it is not a reproducible lockfile and must not be installed.
- requirements-dev.txt keeps the original unpinned pytest, jsonschema, ruff and pre-commit candidates. Exact releases and licences must be evidenced before installation.
- KaTeX is managed in the Node package ecosystem, not pip. There is no KVR package.json or lockfile in this ELMS proposal. Do not create one until the app repository and actual render CLI need are confirmed.
- Do not add test tools to these Python requirements if the eventual application uses other runtimes; select toolchains per actual project.

## 10. Hard gates

1. ELMS is the owner-confirmed canonical application repository (PR #9). Issue #5 tracks the actual web/API/Android implementation baseline and owner-approved target runtimes; do not request another application repository.
2. Owner approves product scope and stack candidates before they become implementation decisions.
3. T5 release, licence, integrity and platform evidence is complete for each dependency before it is selected/pinned.
4. T6 static schema validation needs the separate written owner authorization requested in issue #4.
5. No install, renderer execution, app build, smoke test, CI workflow, cloud provisioning or deployment without separate written authorization.
6. PR #1 remains OPEN / DRAFT / UNMERGED; this proposal grants no merge authority.

## Revision history

| Revision | Date | Summary |
|---|---|---|
| 1.0 | date unverified | Initial two-track rendering/application stack proposal. |
| 1.1 | date unverified | Withdrew Node 20; added Node 26/24/22 LTS posture and Commander 15 constraint; made PostgreSQL major selection comparative and Redis conditional; added UX/UI, testing, security, accessibility, operations and release tool candidates. No stack or tool approved; nothing installed. |
