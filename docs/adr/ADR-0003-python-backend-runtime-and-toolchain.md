# ADR-0003 — Initial Python backend runtime and toolchain

**Status:** ACCEPTED for S1a foundation by owner delegation on 2026-12-28  
**Repository:** googulthalli/ELMS  
**Product:** KVR Studies  
**Working branch:** implementation/s1-backend-foundation-2026-12-28  
**Base branch:** research/learnyst-competitor-product-features-2026-12-27 @ 9f6be54bdeb803cec3a6b59dff63e53e2fbe0dc8  
**Decision scope:** Backend foundation only; not a production deployment baseline.

## Accepted initial pins

| Concern | Pin / choice | Rationale |
|---|---|---|
| Python | CPython 3.14.11 | Current Python 3.14 patch release; supported by Django 6.1. |
| Django | 6.1.4 | Current 6.1 patch release. Includes the 2 December 2026 security fixes, including CVE-2026-124827. |
| Django REST Framework | 3.18.3 | Compatible with Django 5.2/6.0/6.1 and Python 3.11–3.15. |
| Project/lock manager | uv 0.13.12 | Exact pin; checksum is present in the pinned setup-uv action manifest. |
| Manifest | pyproject.toml | One authoritative project manifest with exact direct dependency pins. |
| Lock | uv.lock | Generate with uv 0.13.12 in CI; review and commit generated graph and hashes. Never hand-author. |
| Local/CI database | SQLite | Bootstrap and tests only; not production. |
| Production DB candidate | PostgreSQL 18.7 | Current 18 minor line; supported through November 2030. Host, extensions and backup/restore remain open. |
| Android toolchain | Deferred to S1b | Native Kotlin/Compose direction approved; exact AGP/Gradle/KGP/Compose/minSdk pins require compatibility and device evidence. |

## Django support and upgrade plan

Django 5.2 LTS has extended support through April 2028, but mainstream support ended in December 2025. Django 6.1.4 is current and compatible with DRF 3.18.3, with a shorter support runway through December 2027. Django 6.2 LTS is scheduled for April 2027. Use 6.1.4 for the small initial foundation and create an explicit upgrade to 6.2 LTS after release and DRF compatibility are confirmed. Re-evaluate before 6.1 support ends.

## Dependency and security posture

- Django and DRF are BSD-3-Clause; uv is MIT OR Apache-2.0.
- Exact direct package identities are Django and djangorestframework from PyPI.
- Django 6.1.4 is the patched December 2026 security release. S1a does not enable django.contrib.gis, RasterField, user uploads or GIS drivers.
- DRF 3.18.3 has PyPI provenance metadata. Django publisher/licence metadata and upstream security notes are linked below.
- uv 0.13.12 distribution checksums are verified by the pinned setup-uv action's known-checksum manifest. The action itself is pinned to a full commit SHA.
- CI has contents: read, uses pull_request (not pull_request_target), disables checkout credential persistence and receives no application secrets.
- Transitive licence/vulnerability review remains part of the release gate. Bootstrap CI does not approve the full production dependency supply chain.

## S1a exclusions

No PostgreSQL driver, production database connection, object storage, Redis, task queue, payment SDK, GIS/renderer dependency, authentication provider, Android project or production server is introduced. SQLite is only local/CI bootstrap. PostgreSQL 18.7 remains a production candidate pending host and operational review.

No learner identity, catalogue, question bank, entitlement, attempt, answer, scoring or result logic is implemented.

## Pinned GitHub Actions

| Action | Version | Full commit SHA |
|---|---|---|
| actions/checkout | v7.0.1 | 3d3c42e5aac5ba805825da76410c181273ba90b1 |
| actions/setup-python | v7.1.0 | 6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 |
| astral-sh/setup-uv | v10.4.2 | 36300bab3f61b84e19f32b6bd26b7897f3c7e951 |
| actions/upload-artifact | v7.0.2 | cf430e030ddbb5b0abf93d22962f4752f3646cd9 |

## S1a acceptance

1. CI installs checksum-verified uv 0.13.12 and Python 3.14.11.
2. A generated uv.lock is reviewed and committed.
3. uv lock --check and uv sync --locked --no-dev succeed.
4. python manage.py check succeeds.
5. Tests cover liveness independence, readiness success, database failure and method rejection.
6. All checks pass on the exact PR head.
7. No secrets, production settings, renderer or commerce dependencies appear in the diff.

## Primary sources (checked 2026-12-28)

- Python releases: https://www.python.org/doc/versions/
- Django support: https://www.djangoproject.com/download/
- Django 6.1.4 security notes: https://github.com/django/django/blob/main/docs/releases/6.1.4.txt
- Django 6.1 compatibility: https://docs.djangoproject.com/en/6.1/faq/install/ and https://docs.djangoproject.com/en/6.1/ref/databases/
- Django package metadata: https://pypi.org/project/Django/6.1.4/
- DRF compatibility and provenance: https://www.django-rest-framework.org/ and https://pypi.org/project/djangorestframework/3.18.3/
- uv releases and pinned checksum manifest: https://github.com/astral-sh/uv/releases and https://github.com/astral-sh/setup-uv/blob/36300bab3f61b84e19f32b6bd26b7897f3c7e951/src/download/checksum/known-checksums.json
- uv lockfile behavior: https://docs.astral.sh/uv/concepts/projects/sync/
- PostgreSQL support policy: https://www.postgresql.org/support/versioning/
- GitHub Actions security: https://docs.github.com/en/actions/security-for-github-actions/security-guides/automatic-token-authentication and https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions

**Review trigger:** upgrade to Django 6.2 LTS and compatible DRF when available; re-evaluate Python and uv pins on scheduled dependency review.
