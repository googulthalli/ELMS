# KVR Studies — ELMS

**ELMS is the canonical engineering repository for the KVR Studies website and Android application.**

It contains the product contracts, architecture decisions, application source, tests, build automation and release evidence for one owner-operated KVR Studies competitive-exam preparation business.

## Product surfaces

- Website: public discovery/catalogue, learner portal, checkout, study experience and owner/admin workspace.
- Android: learner companion application using the same backend, identity, entitlements, attempt and result contracts.
- Shared backend: authoritative source for identity, catalogue, content, orders, entitlements, practice attempts and results.

This is one KVR Studies product, not a multi-academy SaaS platform. Do not create a second application repository.

## Accepted engineering architecture

See [ADR-0002](docs/adr/ADR-0002-proposed-kvr-studies-application-architecture.md):

- Django + Django REST Framework modular monolith.
- Server-rendered-first web with progressive enhancement.
- Native Kotlin + Jetpack Compose Android client.
- PostgreSQL 18 as the initial production database candidate.
- No microservices, Redis/Kafka or separate SPA without measured need.

The initial backend runtime and toolchain are in [ADR-0003](docs/adr/ADR-0003-python-backend-runtime-and-toolchain.md). S1a backend foundation is under apps/backend/.

## Current delivery posture

- S1a: minimal Django backend foundation and health probes; verification runs on the exact pull-request head.
- Android S1b: toolchain compatibility and minimum-device matrix remain a separate increment.
- Learner identity, catalogue, entitlements, attempts, scoring, payments and publication rendering are not implemented by the health foundation.
- T5 renderer/dependency/font/data evidence remains a separate gate.
- T6 Phase B remains blocked until its exact written authorization and T5 evidence are present.
- No production deployment or real learner data is authorized by this README.

## Agent engineering skills

The Universal Agentic Engineering Skills Pack is maintained under .agents/skills/. Start with [AGENT_SKILLS_GUIDE.md](AGENT_SKILLS_GUIDE.md), then select the smallest relevant skill set for the task. Skills define procedures and safeguards; they do not grant permissions or replace owner approval.

## Repository working rules

- Work in isolated branches and review through pull requests.
- Never write directly to main.
- Every report records working branch, base/audited branch, full SHAs, changed paths, ahead/behind comparison and verification boundary.
- Do not claim a check passed unless it ran against the exact commit.
- Keep secrets, production data and external spend out of development/CI.
