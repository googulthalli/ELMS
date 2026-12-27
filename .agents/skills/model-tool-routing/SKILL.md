---
name: model-tool-routing
description: Select and combine available models, agent roles, and tools using task requirements, verified capabilities, context needs, privacy constraints, reliability, latency, and budget rather than vendor preference.
metadata:
  version: "2.0.0"
  category: routing
---

# Model and Tool Routing

## Purpose
Route each task to the least costly available combination that can perform it reliably. This skill is provider-neutral: choose by demonstrated capability, not brand.

## Route on task requirements
1. Classify the task: research, planning, code generation, debugging, repository edits, visual inspection, data analysis, review, verification, or deployment.
2. Identify required capabilities: context capacity, code competence, tool calling, structured output, vision, web access, local execution, repository write access, and domain knowledge.
3. Read the current capability profile. Do not assume a capability from a provider, model family, free/paid plan, or IDE.
4. Identify eligible models/runtimes/tools exposed in this session. Record unknown capability claims as unverified.
5. Filter candidates by hard constraints first: privacy/data policy, permissions, context size, tool compatibility, availability, budget/usage cap, and required output format.
6. Compare remaining candidates using task-relevant evidence: observed success on similar work, test performance, reliability, latency, cost, and rate limits. Avoid unsupported global rankings.
7. Choose the lowest-cost option that meets the task's quality and safety threshold. Escalate to a stronger or differently capable option only when evidence shows the current route is insufficient.
8. Keep deterministic verification independent of model confidence: tests, builds, schema validation, diffs, and human review remain authoritative.
9. Record material routing decisions and any failed capability assumptions in the task ledger.

## Role separation
Use roles as responsibilities, not product names: coordinator holds the contract and state; implementer makes the bounded change; reviewer independently searches for defects; verifier runs objective checks. One agent may perform multiple roles on tiny tasks. For high-risk tasks, separate implementation and review contexts where possible.

## Tool routing
Select tools by required operation and permission: inspect before write; local deterministic checks before expensive remote calls; repository-native tools for repository operations when available; approved connectors for external services; least-privilege interfaces for secrets and deployments. Do not assume a particular tool protocol or connector exists. Discover it first.

## Provider and cost neutrality
- The operating model must work with hosted APIs, model gateways, free tiers, local inference, and mixed-provider setups.
- Free-tier availability, quotas, model catalogues, rate limits, and pricing can change. Read current exposed limits instead of hardcoding them.
- Never hardcode model IDs, endpoint URLs, pricing, or provider-specific request parameters in core skills.
- Keep credentials in the user's approved secret manager or runtime configuration. Never copy them into prompts, repository files, logs, or handoff packets.
- Do not route private source code or personal data to an external provider unless the user's policy permits it.

## Stop conditions
Stop and report a capability gap when no available route satisfies required constraints. Do not silently degrade quality, claim a tool ran when it did not, or bypass privacy and authorization boundaries.
