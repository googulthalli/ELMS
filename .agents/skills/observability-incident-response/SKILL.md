---
name: observability-incident-response
description: Design or operate production observability and respond to incidents using logs, metrics, traces, SLOs, runbooks and recovery ownership.
license: MIT
metadata:
  version: "1.0.0"
  profile: specialist
  category: operations
  risk: critical
---

# Observability and Incident Response

## When to Use
- Production readiness, SLO/alert design or service degradation/outage/data delay.
- A production incident needs recovery and post-incident learning.

## When Not to Use
- Local change with no operational impact or production symptom.

## Observability Procedure
1. Identify critical user journeys and service boundaries.
2. Select useful logs, metrics and traces.
3. Define SLIs/SLOs from user impact, workload and criticality.
4. Add correlation and safe structured fields; redact secrets and unnecessary personal data.
5. Define actionable alerts, owners and runbooks.
6. Test dashboards, alert routing, access controls, retention and cost.

## Incident Procedure
1. Preserve evidence and assign incident owner/severity under policy.
2. Determine impact, affected systems/data and current mitigation.
3. Contain safely; prioritize user safety, data integrity and service restoration.
4. Use runbooks and telemetry; separate facts from hypotheses.
5. No destructive recovery/data changes without authorization.
6. Verify recovery with smoke tests and data reconciliation.
7. Communicate via approved channels.
8. After stabilization, record timeline, root cause/contributing factors and blameless actions.

## Outputs
Operational readiness, SLIs/SLOs, dashboards/alerts, runbooks, incident timeline/impact, recovery verification, postmortem and tracked actions.

## Safety
Protect logs/user data. Follow security/privacy incident process when relevant. Do not speculate publicly or expose sensitive details.
