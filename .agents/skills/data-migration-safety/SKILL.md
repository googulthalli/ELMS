---
name: data-migration-safety
description: Plan, review and verify schema/data migrations, backfills, imports, exports and destructive transformations with explicit integrity invariants and tested recovery.
license: MIT
metadata:
  version: "1.0.0"
  profile: specialist
  category: data
  risk: critical
---

# Data Migration Safety

## When to Use
- Schema/database migrations, bulk updates, backfills, imports/exports or storage changes.
- A release changes persisted representation or invariants.

## When Not to Use
- No persisted data or compatibility impact.

## Procedure
1. Identify data owner, classification, tenants, retention and legal obligations.
2. Inspect schema, constraints, indexes, writers/readers, backups, replication and volume.
3. Define pre/post invariants and reconciliation checks; identify null, duplicate, orphan, precision and ordering risks.
4. Choose compatible strategy; prefer expand → migrate/backfill → validate → contract when versions coexist.
5. Design idempotent/resumable batches, checkpoints, rate limits and observability.
6. Test synthetic/sanitized data, including large, empty, malformed and partial failure.
7. Rehearse on an authorized production-like copy; measure duration, locks and downtime.
8. Validate backup restoration/forward recovery. Reverse SQL is not automatically safe rollback.
9. Obtain named owner approval before production execution.
10. Execute with monitoring, pause thresholds and immutable logs.
11. Reconcile counts, samples, constraints and domain invariants.

## Outputs
Migration plan, invariants, rehearsal, runtime range, pause/abort triggers, backup/recovery evidence, approval and reconciliation report.

## Safety
Never test on production/shared databases. Do not expose sensitive data. Stop on unexplained counts, constraint violations, missing backup or unclear ownership.
