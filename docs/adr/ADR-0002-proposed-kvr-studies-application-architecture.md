# ADR-0002 — KVR Studies application architecture

**Status:** ACCEPTED — architecture direction approved by the product owner on 2026-12-28  
**Date:** 2026-12-28 UTC  
**Decision owner:** KVR Studies product owner  
**Repository:** `googulthalli/ELMS`  
**Related tracker:** [Issue #5 — S0 implementation baseline](https://github.com/googulthalli/ELMS/issues/5)  
**Related contract:** [MVP 0 practice-attempt contract v1.0](../contracts/KVR_MVP0_PRACTICE_ATTEMPT_CONTRACT_v1.0.md) and [v1.1 addendum](../contracts/KVR_MVP0_PRACTICE_ATTEMPT_CONTRACT_ADDENDUM_v1.1.md)

## Context

ELMS is the owner-confirmed engineering repository for the KVR Studies web and Android applications. The tracked tree contains product direction, requirements, content/rendering contracts, candidate toolchains, synthetic fixtures and a technology-neutral practice-attempt contract. It does not yet establish an application runtime, build manifest, Android project, API entry point or reproducible build/test path.

The product direction is one owner-operated academy, not a default multi-tenant SaaS platform. The first proof is a synthetic learner journey: browse package → start/resume attempt → save answer → submit → deterministic result. Web and Android must use the same authoritative server-side identity, access, attempt and scoring rules. The owner has limited engineering capacity, so ongoing maintenance burden and operator workflow are primary constraints.

The earlier stack proposal listed FastAPI, Django/DRF, React/Next.js, Kotlin/Compose and PostgreSQL as candidates. The product owner explicitly approved the direction below on 2026-12-28. Exact backend runtime pins are recorded in ADR-0003. Hosting, payment provider, object storage and deployment topology remain open.

## Accepted architecture direction

Owner approval was given in the commissioning conversation on 2026-12-28. The accepted choices are:

1. Use a **modular monolith** with one authoritative backend and relational source of truth. Keep domain boundaries explicit; do not introduce microservices for the first shipment.
2. Prefer **Django + Django REST Framework** as the backend candidate. Use Django's integrated authentication, permissions, ORM, migrations and admin capabilities to reduce bespoke operator/admin tooling. Keep domain invariants in service/domain modules and expose versioned API contracts for Android.
3. Prefer **server-rendered Django web pages with progressive enhancement** for the first web slice. Add a separate React/Next.js application only if validated SEO, interaction or UX requirements justify the additional build, auth, deployment and maintenance surface.
4. Prefer **native Kotlin + Jetpack Compose** for Android. The Android app is a client of the same backend contract, not a second source of business rules.
5. Prefer **PostgreSQL 18** as the conservative initial database candidate. Revisit PostgreSQL 19 only after host, extension, migration and operational compatibility are verified.
6. Start without Redis, Kafka, Kubernetes, a service mesh or a dedicated search engine. Use the database and a bounded job/outbox approach where sufficient; add infrastructure only when measured demand or isolation requirements justify it.
7. Keep the content/rendering pipeline separated from learner request paths. Render and validate at controlled import/review/publication stages; do not execute arbitrary LLM-authored code.
8. Keep exact runtime, patch versions, package manager, lock format, API authentication mechanism, hosting, object storage, payment provider and deployment topology **OPEN** until the compatibility and owner-decision gates below are satisfied.

## Alternatives considered

| Option | Disposition | Rationale |
|---|---|---|
| Django + DRF modular monolith, server-rendered web, native Android | **Preferred proposal** | Strong integrated admin/auth/ORM/migrations for an owner-operated product; one Python backend; DRF provides the Android API; fewer independently operated systems. |
| FastAPI + SQLAlchemy/Pydantic + separate admin and web frontend | Viable alternative | API-first and flexible, but admin/editorial workflows, permissions and staff tools require more composition and maintenance. Choose if API-specific needs materially outweigh integrated admin value. |
| Next.js web + FastAPI backend + Kotlin Android | Deferred | Rich frontend flexibility, but creates three independently built client/server surfaces and more auth, deployment, accessibility and integration work than the first proof requires. |
| Microservices / event-driven platform / distributed queue | Rejected for initial slice | No measured scale, independent ownership or isolation requirement supports the operational complexity. Revisit only with evidence. |
| React Native / cross-platform mobile | Deferred | No iOS requirement is established; native Android platform integration and Compose-first official guidance favour native Kotlin unless future platform needs change. |

## Version and compatibility posture

This ADR leaves cross-platform and deployment pins to technical baseline records. Initial backend runtime pins are recorded in ADR-0003. Android toolchain versions and minimum SDK remain deferred until AGP/Kotlin/Compose compatibility and AP/TS device coverage are verified.

- Django's official support table lists Django 5.2 LTS with extended support through April 2028, Django 6.1 with support through December 2027, and Django 6.2 LTS as a future April 2027 release. DRF currently documents support for Django 5.2, 6.0 and 6.1 and Python 3.11–3.15.
- Python 3.14 is in bug-fix support through October 2030 and is supported by Django 5.2.8+. Python 3.13 remains supported through October 2029. Verify the exact wheels and native dependencies for the actual renderer/target OS before selecting.
- PostgreSQL 18 and 19 are supported. PostgreSQL 19.0 was released in November 2026; 18 is the conservative maturity candidate.
- Node.js 20 is EOL and must not be selected. Node 26 is LTS; Node 27 is Alpha. Node is not required for the initial server-rendered backend unless a selected tool (for example, the approved math-rendering CLI) requires it.
- New standard Android apps and updates submitted to Google Play must target API 36 or higher from 31 August 2026. Compose is the official Android UI direction. Minimum supported API and device coverage require audience evidence.

Version sources are listed in the Round-11 audit report and must be rechecked at implementation start.

## Consequences

### Positive
- Shared server-side domain rules reduce web/Android divergence in access, attempt timing, idempotency and scoring.
- Integrated admin/auth/ORM reduces the amount of custom staff tooling for a small owner-operated business.
- Server-rendered-first web reduces initial frontend/toolchain complexity.
- A modular monolith is simpler to test, deploy, back up and operate than a distributed system.

### Costs and risks
- Django and DRF versions must remain compatible; migrations and upgrades need an explicit cadence.
- Server-rendered web may need selective progressive enhancement for exam-player responsiveness and accessible autosave states.
- Native Android requires a separate Kotlin/Gradle toolchain and device testing.
- A single backend is a critical service; backup/restore, observability, access controls and release discipline are mandatory before real learner data.
- Rendering dependencies and assets have separate T5 evidence obligations; this ADR does not approve them.

## Remaining decisions outside this architecture approval

1. Accept or reject Django + DRF as the backend direction.
2. Accept or reject server-rendered-first web; identify any required SEO/interactive experience that changes this.
3. Accept or reject native Kotlin + Compose Android.
4. Confirm PostgreSQL 18 candidate or request a host-driven alternative.
5. Choose exact Python/Django/DRF/PostgreSQL versions after compatibility and hosting evidence.
6. Choose package manager and lockfile policy; identify dependency evidence owner.
7. Assign content/schema, renderer/assets, operations and release owners.
8. Confirm the first exam stream, question types, attempt policy, timing/expiry, marking and result-release rules.
9. Confirm Android minimum API/device matrix and Play commerce approach.
10. Ratify security and accessibility targets.

## Validation required after approval

Before calling the backend S1a foundation complete:
- fresh checkout can install from the approved lockfiles without undocumented steps;
- formatter, linter, type/static checks, unit/integration tests and production build run successfully on an exact commit;
- a health path is available with safe readiness/liveness semantics;
- database migrations apply to an empty database and a documented upgrade path;
- authentication and object-level authorization tests cover positive and negative paths;
- no secrets or production data are used in tests;
- accessibility and localization baselines are documented for web and Android;
- CI is read-only by default and required-check names are observed from actual successful runs before ruleset enforcement;
- deployment, backup/restore, rollback and operations ownership are documented before production.

## Review triggers

Revisit if the owner prioritizes a mobile-first experience, requires iOS, validates a need for a standalone SPA, chooses a hosting platform that materially changes the database/runtime options, or evidence demonstrates that the modular monolith cannot meet agreed scale/reliability targets.

**Approval boundary:** this ADR authorizes the architecture direction and the first isolated backend foundation increment. It does not authorize production deployment, paid services, production data, payment integration, hosting selection, an Android minimum-SDK choice or T6 Phase B. T5 renderer/font/map-data approval remains separate.


## Approval record

The product owner explicitly approved all recommendations on 2026-12-28 and directed implementation to proceed. This approval covers the architecture direction above and the isolated S1a backend foundation. It does not waive review, verification, T5/T6, privacy/security or release gates.
