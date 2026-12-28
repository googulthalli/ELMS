# KVR Studies backend — S1a foundation

This directory contains the first backend foundation slice for KVR Studies.

## Pinned toolchain

- CPython 3.14.11 (.python-version)
- Django 6.1.4
- Django REST Framework 3.18.3
- uv 0.13.12
- SQLite for local development and initial CI smoke tests only

See ADR-0003 for source evidence, rationale, security posture and deferred decisions.

## Local setup

Install the pinned Python and uv versions using the official project installers. Then, from this directory:

```bash
uv sync --locked
uv run python manage.py migrate
uv run python manage.py check
uv run python manage.py test --verbosity 2
uv run python manage.py runserver
```

The first CI run on the bootstrap PR generates uv.lock and publishes it as a short-lived workflow artifact. The lockfile must be reviewed and committed before this foundation can be called reproducible. Do not hand-edit uv.lock.

## Health probes

- GET /health/live — process liveness; deliberately does not query the database.
- GET /health/ready — readiness; executes a minimal database query and returns a generic 503 if the database is unavailable.

Both endpoints disclose no secrets, connection strings or internal exception text.

## Explicit limitations

This is not a production deployment. It has no learner identity API, catalogue, orders, entitlements, attempts, scoring, payment integration, renderer, upload handling, PostgreSQL driver or hosting configuration. SQLite is not the production database. PostgreSQL 18.7 is the selected candidate pending host/backup/restore review.

Do not add real learner data or production credentials. Do not infer that a successful health check makes the product production-ready.
