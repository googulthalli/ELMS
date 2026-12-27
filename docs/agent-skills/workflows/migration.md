# Data Migration Workflow

`data-migration-safety` → inventory/schema/ownership → invariants/reconciliation → rehearsal on sanitized copy → backup/recovery proof → named production approval → controlled execution → reconcile → verify.

Never infer reversibility from a reverse script. Stop if backup is missing or counts are unexplained.
