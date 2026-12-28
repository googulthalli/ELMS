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

### Resolved S1a dependency graph

The CI-generated lock resolves these packages only: Django 6.1.4, djangorestframework 3.18.3, asgiref 3.14.0, sqlparse 0.6.1 and tzdata 2026.6. All distributions in uv.lock have SHA-256 hashes. The CI artifact ZIP SHA-256 was 7b436cff5944689c8746e255d4f4d8b4331e778b0603aff28745cea78e3c8a27; the extracted and committed uv.lock SHA-256 is d2a17dbce8579d8f37b653c5cafc487b67316fc4c90af215f302e5a02c0ed440. The second exact-head CI run 52211258025 succeeded at code head 551c3a35bcac5170e1338cfd898dd63579cc2caf.

**Residual dependency risk — sqlparse (tracked in [Issue #17](https://github.com/googulthalli/ELMS/issues/17); owner/security review required before production):** Django requires sqlparse. The locked 0.6.1 release is the final release and its maintainer has ended active maintenance. It fixes the known 2026 advisories affecting versions through 0.6.0, including CVE-2026-112307; however, no future fixes are planned. S1a does not expose SQL parsing/formatting to user-controlled input and application SQL must use Django ORM/parameterized queries. Reassess this transitive dependency at each Django upgrade and before any feature that parses or formats untrusted SQL. This is a documented residual risk, not a claim that the dependency is actively maintained.


- Django and DRF are BSD-3-Clause; uv is MIT OR Apache-2.0.
- Exact direct package identities are Django and djangorestframework from PyPI.
- Django 6.1.4 is the patched December 2026 security release. S1a does not enable django.contrib.gis, RasterField, user uploads or GIS drivers.
- DRF 3.18.3 has PyPI provenance metadata. Django publisher/licence metadata and upstream security notes are linked below.
- uv 0.13.12 distribution checksums are verified by the pinned setup-uv action's known-checksum manifest. The action itself is pinned to a full commit SHA.
- asgiref 3.14.0 is published under the Django Software Foundation PyPI project owner; PyPI shows no Trusted Publishing provenance for this release. sqlparse 0.6.1 has no PyPI provenance. tzdata 2026.6 has PyPI-verified GitHub Actions provenance. The lock hashes protect integrity but do not replace publisher/provenance review.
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
| actions/upload-artifact | v7.0.2 | cf430e030ddbb5b0abf93d22962f4752f3646cd9 (bootstrap artifact run only; no longer in persistent workflow) |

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
- Resolved transitive package metadata: https://pypi.org/project/asgiref/3.14.0/, https://pypi.org/project/sqlparse/0.6.1/, https://pypi.org/project/tzdata/2026.6/
- sqlparse maintenance notice and 0.6.1 security fixes: https://sqlparse.readthedocs.io/en/stable/changes.html; https://osv.dev/vulnerability/GHSA-xmww-55xg-h3vc; https://osv.dev/vulnerability/GHSA-f2ff-p2ww-7p4p
- uv lockfile behavior: https://docs.astral.sh/uv/concepts/projects/sync/
- PostgreSQL support policy: https://www.postgresql.org/support/versioning/
- GitHub Actions security: https://docs.github.com/en/actions/security-for-github-actions/security-guides/automatic-token-authentication and https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions

**Review trigger:** upgrade to Django 6.2 LTS and compatible DRF when available; re-evaluate Python and uv pins on scheduled dependency review.
