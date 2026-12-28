# D-01 — KVR Studies implementation baseline within ELMS

**Status:** PARTIALLY RESOLVED — canonical repository confirmed; implementation baseline remains to be established  
**Tracking issue:** [ELMS #5](https://github.com/googulthalli/ELMS/issues/5)  
**Engineering repository:** `googulthalli/ELMS`  
**Product/application name:** **KVR Studies**  
**Applications in scope:** KVR Studies web application and Android application  
**Working branch:** `audit/d01-owner-intake-and-current-state-2026-12-28`  
**Base branch:** `research/learnyst-competitor-product-features-2026-12-27`  
**Base HEAD:** `e61a911fc5d2315ec1b666043341b72eaad8ae9f`

## 1. Owner-confirmed project identity

The owner confirms that ELMS was created to build, test and ship both the KVR Studies web application and Android application. ELMS is the canonical engineering repository for this product.

This resolves the earlier question about whether a separate canonical application repository should be found or created. **Do not ask the owner to identify another repository, and do not create a second application repository.**

This is an owner-provided project-direction fact. It does not, by itself, prove that application code or a configured build pipeline is already present.

## 2. Current source-backed repository state

The repository source audit found KVR product specifications, contracts, candidate stack documentation, fixture inputs and the Universal Agentic Engineering Skills Pack. It did not identify an implemented web application, backend/API project, Android project, application package manifests/lockfiles, deployment configuration or renderer entry point in the audited tree.

Therefore distinguish:

- **Purpose/ownership:** confirmed — ELMS is the engineering repository for KVR Studies.
- **Implementation state:** not yet demonstrated by the audited source tree.
- **Technology decisions:** not yet frozen; candidate choices in product documents are proposals, not selected stack.
- **Delivery capability:** not yet demonstrated by a reproducible app build, test and release path.

The absence of an implementation in the audited tree is not a reason to move the product elsewhere. It is the starting point for a controlled implementation baseline inside ELMS.

## 3. Remaining implementation-baseline inventory

Inspect existing files and owner requirements before adding scaffolding. Record each decision with source evidence, rationale, alternatives, constraints and approval status.

| Domain | Required baseline |
|---|---|
| Web application | Framework, language, rendering/SSR model, runtime, package manager, manifest and lockfile |
| Backend/API | Language/framework/runtime, API style, authentication boundary, package manager, manifest and lockfile |
| Android | Native/cross-platform approach, Gradle/build wrapper, JDK/SDK, Kotlin/Compose or alternative, minimum/target API and device matrix |
| Shared architecture | Monolith/module boundaries, web/API/mobile contracts and deployment topology |
| Canonical content model | Schema owner, source representation, schema versioning, validation, migrations and compatibility policy |
| Rendering | KaTeX/MathML handling, Matplotlib use, KVR SVG renderer entry point, import/publication-time boundary, generated asset ownership |
| Data | Database choice/version, migrations, backup/restore, object storage and retention |
| Quality | CI workflows, format/lint/type/test/schema/security checks, build commands and test data policy |
| Delivery | Development/staging/production targets, release artifacts, signing, deployment, rollback and release owner |
| Operations | Secrets, observability, incident/support ownership, SLOs, RPO/RTO and cost constraints |
| Accessibility/localization | Web and Android accessibility acceptance, Telugu/English content, font and shaping strategy |

Do not promote FastAPI/Django, React/Next.js, Kotlin/Compose, PostgreSQL majors, Node/Python releases or any package candidate to an approved decision solely because it appears in an ELMS proposal.

## 4. Evidence rules

For every material finding, record:
- repository path and exact branch/ref;
- full commit SHA inspected;
- manifest/configuration line or source location;
- verified / absent / inferred / owner-confirmed / proposed / not decided status;
- command and environment for any executed check, including exit code and artifact identity.

An owner statement establishes product intent and authority; source inspection establishes what is implemented. Do not conflate them.

## 5. Controlled implementation sequence

1. **Baseline inventory:** inspect the full ELMS tree, branches, instructions, manifests, lockfiles, workflows, tests, release assets and deployment configuration.
2. **Requirements reconciliation:** map the KVR Studies web and Android user journeys and MVP 0 scope to concrete system capabilities.
3. **Architecture decision:** compare the smallest maintainable web/backend/Android architecture against budget, owner capacity, Telugu content, accessibility and operational needs. Record proposed decisions in ADRs for owner acceptance where required.
4. **Foundation slice:** after the required technology decisions are accepted, establish a reproducible development setup and the smallest vertical slice with real build/test evidence.
5. **Web and Android increments:** implement independently verifiable features while freezing shared API/content contracts first.
6. **Rendering and content pipeline:** implement authoring/import validation and publication-time rendering without placing expensive rendering on learner question-open paths.
7. **Shipment readiness:** CI, security/privacy, accessibility, device/browser tests, signing, backups, observability, release/rollback and staged rollout evidence.

Keep each increment reviewable and reversible. Do not build a broad platform scaffold before the stack and first vertical slice are grounded.

## 6. D-01 acceptance gate

D-01 may be closed when:
1. ELMS is recorded as the canonical KVR Studies engineering repository (owner-confirmed — satisfied).
2. The current implementation baseline is inventoried against an exact branch/HEAD.
3. Web, backend and Android stack/runtime/package-manager decisions are recorded as approved or explicitly deferred with an owner and decision date.
4. Canonical schema, renderer and asset boundaries are defined or assigned as explicit open decisions.
5. Reproducible build/test entry points and delivery targets are identified or their creation is approved as the next implementation slice.
6. The evidence-backed baseline and unresolved owner decisions are linked from Issue #5.

Closing D-01 does not automatically approve dependencies, hosting costs, production deployment or T6 Phase B.

## 7. Separate gates that remain

- **T5 / Issue #3:** NOT COMPLETE. Exact dependency, transitive/native, integrity, font and licence evidence must be completed against the selected implementation and distribution targets.
- **T6 / Issue #4:** Phase A fixture authoring exists. Phase B execution remains separately authorization-gated.
- **Skills validator:** current execution result remains NOT RUN in this audit; a pinned local checkout and exact run evidence are required.
- **CI/governance:** do not claim checks exist or pass until verified from live workflows and runs. Any governance change must follow applicable repository authorization/review requirements.

## 8. Owner-confirmed direction and remaining decisions

Confirmed:
- Repository: `googulthalli/ELMS`.
- Product: KVR Studies.
- Targets: web application and Android application.
- Purpose: build, test and ship.

Still to be established from requirements/source evidence and approved where required:
- exact web/backend/Android frameworks and runtimes;
- package managers and lock policies;
- database and hosting/deployment targets;
- canonical schema and renderer ownership;
- first vertical shipment slice and acceptance criteria.

**This document supersedes the prior Route A / Route B framing.** No separate application-repository decision is outstanding.
