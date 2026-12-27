---
name: release-operations
description: Prepare and execute a human-authorized release with artifact provenance, deployment checks, migrations, staged exposure, rollback/forward recovery and user communication.
license: MIT
metadata:
  version: "1.0.0"
  profile: specialist
  category: release
  risk: critical
---

# Release Operations

## When to Use
- Release candidate, package/app publication, production deployment or configuration change.
- Release has migrations, user impact or staged rollout.

## When Not to Use
- Local development or draft PR work not ready for release review.

## Procedure
1. Confirm release/deployment/support owners and required approvals.
2. Verify mandatory quality gates, defects, security/privacy, accessibility and compatibility.
3. Record exact source commit, version, build environment, dependency lock, artifact digest/signature and reports. Ensure tested artifact is released artifact.
4. Review notes, known issues, impact, flags and config changes.
5. Check migrations, compatibility, backup and recovery evidence.
6. Choose rollout strategy proportionate to blast radius.
7. Define health thresholds, pause/stop triggers and rollback/forward recovery.
8. Obtain named human release authorization.
9. Deploy via approved pipeline; verify artifact identity, smoke tests, critical journeys and telemetry.
10. Expand exposure only after health criteria pass; pause/rollback/forward-fix when triggered.
11. Communicate and monitor observation window.
12. Record evidence, incident and follow-up.

## Rollback Reality
Binary rollback may be unsafe after schema/data changes or external side effects. Test recovery; reverse script is not proof.

## Outputs
Release checklist, artifact provenance, approvals, deployment/health record, rollback/forward plan, release notes and post-release review.

## Human Boundary
Agents prepare/validate; human authorizes production release and irreversible changes unless explicitly governed automation permits otherwise.
