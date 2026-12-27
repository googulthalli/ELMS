---
name: model-tool-routing
description: Select and combine available models, inference providers, gateways, agent roles and tools using task requirements, verified capabilities, privacy, quality, reliability, latency and budget rather than vendor preference.
license: MIT
metadata:
  version: "1.1.0"
  profile: core
  category: routing
  risk: safe
---

# Model and Tool Routing

## When to Use
- Choosing a model/provider/gateway, IDE agent, harness or tool.
- Work under free-tier/quota, usage, latency, privacy or cost constraints.
- An existing route fails or task shifts between providers.

## When Not to Use
- User mandates a specific route and the active environment has verified requirements.

## Procedure
1. Classify task and required quality threshold.
2. Identify needed capabilities: reasoning/coding, context, tool calls, structured output, vision/audio, web, local files, shell, repo writes, tests, delegation and persistence.
3. Apply hard constraints: data/privacy, approved providers, license, permissions, compatibility, context, availability, quotas, budget and output format.
4. Inspect live capability profile via agent-runtime-discovery; don't infer from brand/model/plan.
5. Build eligible set from actually exposed hosted APIs, gateways, free routes or local inference.
6. Compare task-specific evidence: observed success, test results, tool-call reliability, latency, cost and rate limits. Avoid unsupported global ranking.
7. Choose least-cost route meeting safety/quality threshold. Escalate only when evidence requires.
8. Test exact API dialect and features needed: request/response, tool calls, streaming, structured schema, vision/audio, context, cancellation, errors and rate limits.
9. Separate model/provider from harness: inference does not imply filesystem, shell or repository tools.
10. Keep tests/builds/review independent of model confidence.
11. Record route, reason, rejected alternatives, limits, adapter assumptions and fallback.

## Free/Local Routes
Free chat, free API quota, open weights, trial credits and free local software are distinct. Quotas/models/regions may change. Check billing activation and commercial terms. Local inference has hardware, power, storage and maintenance costs. Never send private code/personal data externally without permission.

## Outputs
Capability matrix, eligible routes, selected route and rationale, limits, harness fit, fallback and verification strategy.

## Stop Conditions
Stop if no route meets privacy, permissions, quality, compatibility and budget. Do not silently lower criteria or bypass policy.
