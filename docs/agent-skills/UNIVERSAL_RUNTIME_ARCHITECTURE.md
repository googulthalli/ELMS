# Universal Runtime and Adapter Architecture v1.1.0

## Objective
One engineering operating model across interchangeable models, inference providers/gateways, arenas, IDEs, agent harnesses, execution environments, tools, protocols and repository hosts.

## Independent layers

| Layer | Responsibility | Replaceable? |
|---|---|---|
| Model | Reasoning/generation engine | Yes |
| Inference provider | Serves model requests | Yes |
| Gateway/router | Routes model requests | Yes |
| Arena/evaluator | Compares responses or publishes evaluations | Yes; not necessarily API |
| Agent runtime/harness | Context loop, tools, edits, approvals, delegation | Yes |
| IDE/interface | User surface | Yes |
| Execution environment | Filesystem/compute | Yes |
| Tools/connectors | Files, shell, tests, browser, repo host | Yes |
| Protocol/adapter | Connects layers | Yes |
| Core skill | Procedure, safeguards and evidence | Must remain independent |

One product may combine layers; don't assume. An API key does not imply filesystem, shell, browser, repo permission or orchestration.

## Core vs adapter vs configuration

**Core** contains procedures, acceptance criteria, invariants, safety rules and evidence. It must not require provider/model ID/endpoint/pricing, subscription, IDE command, proprietary tool or vendor directory.

**Adapter** translates discovery/invocation and abstract operations to the active environment. Declare target/version, path, protocol, permissions, gaps and fallback. Version separately; do not weaken core acceptance.

**Configuration** contains user-selected provider/model/account/endpoint, credential reference, data policy and budget. Secret values stay in approved secret storage; never commit or copy into prompts/logs/handoffs.

## Capability-first interface
Each new session runs `agent-runtime-discovery`. Record available/unavailable/restricted/unverified with evidence, scope, limits and fallback. Minimum groups: skill loading; repository/VCS read-write; shell/code; tests/build/lint/type; network/package registry; browser/API; host issues/changes/checks/releases; artifacts/session persistence; delegation; multimodal/structured output when required.

A marketed feature is not proof it is enabled in the current account/version/session.

## Abstract operation contract
Skills ask for intent operations: `read_file`, `list_files`, `inspect_repository`, `inspect_worktree`, `write_patch`, `run_command`, `run_test`, `build_project`, `inspect_artifact`, `search_sources`, `open_reference`, `inspect_model_catalogue`, `open_change_request`, `inspect_review`, `inspect_checks`, `integrate_change`, `save_handoff`, `load_handoff`.

Adapters map to a verified connector/CLI/API/manual procedure. Unsupported, restricted, failed and unverified are distinct; a fallback never pretends the original operation ran.

## Routing and cost
Route using task quality threshold, context/tool/structured/multimodal needs, privacy/residency, harness integration, availability, quotas, rate limits, budget, latency and reliability. Free chat is not free API; open weights are not hosted inference; trials expire; local software has hardware/ops costs. Do not hardcode dynamic models/prices/quotas. Compatibility labels do not ensure feature parity.

## Graceful degradation
- No loader: provide SKILL.md as ordinary instructions.
- Read-only repo: prepare patch, don't claim writes.
- No shell/tests: static review, mark checks unverified.
- No network: local evidence, disclose freshness gap.
- No host connector: permitted local VCS or human patch.
- No subagents: sequential roles, disclose independence limit.
- Context switch: handoff, rediscover, verify checkout.

## Conformance
Environment must load/receive skills; discover actual capabilities; preserve task contract/safety/approvals; map abstract operations to actual tools/fallback; produce truthful evidence; export/import secret-free handoff; continue safely across switches.

## Non-goals
Does not promise every IDE loads all skills, all providers are free, API dialect parity or permanent product paths. Portability means capability negotiation, replaceable adapters and durable task contracts.
