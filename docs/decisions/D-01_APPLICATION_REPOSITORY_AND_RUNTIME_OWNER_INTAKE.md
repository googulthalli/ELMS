# D-01 — Application repository and runtime owner intake

**Status:** BLOCKED — owner decision required  
**Tracking issue:** [ELMS #5](https://github.com/googulthalli/ELMS/issues/5)  
**Repository:** `googulthalli/ELMS` (specification, governance and skills repository)  
**Working branch:** `audit/d01-owner-intake-and-current-state-2026-12-28`  
**Base branch:** `research/learnyst-competitor-product-features-2026-12-27`  
**Base HEAD:** `e61a911fc5d2315ec1b666043341b72eaad8ae9f`  
**Purpose:** Make the unresolved owner decision explicit and collect only the minimum information needed to start source-repository discovery. This document does not choose a stack or authorize app implementation.

---

## 1. What is established

The ELMS research branch contains KVR product specifications, contracts, candidate stack guidance, P0 JSON fixtures and skills. In the repository tree inspected for this packet, no KVR application implementation, application-owned package manifest/lockfile, backend project, Android project, deployment configuration or implemented renderer entry point was identified.

The KVR proposal deliberately keeps framework, runtime, database, package manager, cloud provider and tooling choices open until the actual application source and target surfaces are discovered. For example, FastAPI/Django, React/Next.js, Kotlin/Compose, PostgreSQL major, Python toolchain and Node package manager are candidates, not decisions.

**Do not infer that the application does not exist.** It may live in another repository or organization. The canonical repository has not yet been identified in the ELMS project record.

## 2. Required owner decision — choose exactly one route

### Route A — Existing application repository (preferred where one already exists)

Provide:
- Canonical GitHub repository URL.
- Default branch.
- Confirmation that the connected GitHub identity can read it, or identify the account/person who can grant read access.
- Whether the repository contains web, backend, Android, renderer, or more than one of these.

No credential, PAT, SSH private key, password or secret should be pasted into an issue or chat. Grant access through GitHub's normal repository permission controls.

### Route B — New application repository

Explicitly state that a new KVR application repository should be created, and identify:
- Intended owner/account or organization.
- Desired repository name and visibility.
- Who will administer it.
- Whether the repository should begin empty or from an existing approved template.

Selecting Route B is a consequential repository/ownership decision. This intake packet does not itself create that repository.

## 3. Minimum discovery inventory

For the selected repository, discovery will record values from source evidence—not from memory or proposals.

| Surface | Evidence to identify |
|---|---|
| Web frontend | Framework, language, runtime version, package manager, manifest and lockfile |
| Backend/API | Language/framework/runtime, package manager, manifest/lockfile, API entry point |
| Android | Native/cross-platform technology, Gradle/build wrapper or equivalent, JDK/SDK/API levels, supported device matrix |
| Content model | Canonical owner of KVR content schema, versioning/migrations, validation boundary and compatibility policy |
| Rendering | Import/publication-time renderer entry point, adapters, exact package manifests and asset/font ownership |
| Quality | Existing CI workflows, build/lint/type/test/schema/security commands and current status |
| Delivery | Dev/staging/prod deployment targets, environments, release process and rollback owner |
| Operations | Data stores, object storage, backups/restore, observability, incident/support ownership |

For each item, record the file path, exact ref/commit, relevant line or manifest evidence and whether it is verified, absent, inferred or still unknown.

## 4. Discovery acceptance gate

D-01 can be marked resolved only when all are true:

1. The canonical application repository is named, or Route B is explicitly selected with owner/visibility/name.
2. The required read access is confirmed.
3. Discovery records the default branch and exact audited HEAD SHA.
4. Actual web/backend/Android runtimes, package managers, manifests, lockfiles, CI commands and deployment targets are inventoried; genuinely absent surfaces are recorded as absent rather than guessed.
5. Canonical schema, rendering and asset ownership boundaries are identified or explicitly left as named owner decisions.
6. A concise source-backed implementation baseline is linked from Issue #5.
7. No stack candidate is silently promoted to an approved decision.

D-01 completion does not approve the product requirements, select dependencies, approve hosting, authorize production work or authorize T6 Phase B.

## 5. Work sequence after the decision

1. Read-only repository discovery: repository identity, branch, worktree, instructions, manifests, lockfiles, source modules, CI and deploy configuration.
2. Build a source-backed system map and dependency/runtime compatibility matrix.
3. Compare the observed implementation against the KVR product/content contracts; report gaps without rewriting the app to fit a speculative architecture.
4. Identify the smallest low-risk vertical shipment slice and define acceptance tests at its real entry point.
5. Complete T5 against actual runtime/distribution targets, including exact artifacts, integrity, licences, transitive/native dependencies and asset rights.
6. Prepare T6 Phase B plan against the real renderer entry point. Execution remains separately gated.

## 6. Explicit non-goals and safety boundary

This is a documentation/intake increment only. It does not:
- create, rename, migrate or transfer an application repository;
- write application source, runtime manifests, dependency locks or migrations;
- install or download packages or execute package lifecycle scripts;
- run renderers, builds, tests or smoke checks;
- modify CI/workflows, branch protection, CODEOWNERS, secrets, environments or permissions;
- provision cloud resources or deploy;
- approve product scope, framework, database, package manager, provider or dependencies;
- authorize T6 Phase B.

## 7. Current related gate status (snapshot)

- D-01 / Issue #5: OPEN — owner repository/runtime decision missing.
- T5 / Issue #3: NOT COMPLETE — evidence gaps remain, and final dependency assessment depends on actual target runtime and distribution surfaces.
- T6 / Issue #4: Phase A fixture authoring exists; Phase B remains separately authorization-gated.
- Validator: source is present, but this session did not execute it; current result is NOT RUN, not pass or fail.
- PR #1: remains owner-controlled; this packet does not change its state or merge authority.

---

**Owner response template**

```text
D-01 decision: ROUTE A / ROUTE B

If ROUTE A:
Repository URL:
Default branch:
Read access confirmed by:
Contains: web / backend / Android / renderer / other:
Known deployment target(s):

If ROUTE B:
Owner account/organization:
Repository name:
Visibility:
Administrator:
Empty repo or approved template:

Known stack details (optional; source discovery will verify):
Web:
Backend:
Android:
Schema owner:
```
