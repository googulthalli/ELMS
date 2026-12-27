# Universal Runtime and Adapter Architecture v2.0.0

## Objective
Allow the same engineering operating model to run across different models, inference providers/gateways, IDEs, agent harnesses, execution environments, tool protocols, and repository hosts without rewriting the core skills.

## 1. Separate the layers
| Layer | Responsibility | Replaceable independently? |
|---|---|---|
| Model | Generates/reasons over content | Yes |
| Inference provider/gateway | Serves or routes model requests | Yes |
| Agent runtime/harness | Maintains loop, context, tool calls, and delegation | Yes |
| Interface | IDE/editor/CLI/desktop/web surface | Yes |
| Execution environment | Local/remote/container/sandbox compute and filesystem | Yes |
| Tool integration | Filesystem, terminal, tests, browser, VCS, API, database | Yes |
| Protocol/adapter | Exposes capabilities to the runtime | Yes |
| Core skill | Reusable task procedure and acceptance rules | Must remain independent |

A product may combine several layers. Do not assume it does. A model endpoint alone does not imply filesystem access, shell execution, repository write permission, browser access, or agent orchestration.

## 2. Core versus adapters
**Core** contains task intent, engineering methods, safety rules, acceptance criteria, evidence requirements, and handoff contracts. It must not contain named model IDs, provider endpoints, provider-specific API parameters, model pricing, subscription assumptions, IDE-specific key bindings, proprietary tool names, or one host's invocation syntax.

**Adapters** translate environment-specific details into abstract capabilities. Keep one adapter per runtime/tool family, version it separately, and do not fork core behavior. Examples of adapter responsibilities: skill discovery/invocation; repository read/write; shell execution; test execution; browser; pull/merge request operations; model metadata; context persistence.

**Configuration** contains user-selected provider/model, endpoint, credentials reference, budget, data policy, and tool permissions. Keep secrets in the user-controlled secret store or runtime configuration. Never place secret values in repository files or handoffs.

## 3. Capability-first interface
At session start, create a capability profile. Each capability is one of: available, unavailable, restricted, or unverified. Include permission scope, limit, evidence, and fallback. Do not treat marketing/product documentation as proof that a capability is available in the current session.

Minimum capability groups:
- Read/write repository files and inspect git/worktree.
- Execute shell and language code.
- Run build, tests, lint, type checking, and package tooling.
- Access network and package registries.
- Use browser and external APIs.
- Operate repository-host features: branches, issues, change requests, checks, releases.
- Read/write artifacts and persist session state.
- Delegate to subagents or parallel workers.
- Use multimodal inputs and structured tool calling where required.

## 4. Abstract operation contract
Skills should request operations by intent, not tool brand. Examples:
- read_file(path), list_files(path), write_patch(diff), inspect_worktree().
- run_command(command, working_directory, timeout), run_test(target).
- search_sources(query, scope), open_reference(reference).
- inspect_repository(), create_change_request(summary), inspect_review_status().
- save_handoff(packet), load_handoff(reference).

An adapter maps an operation to the currently available connector, CLI, API, or manual process. It must report unsupported, restricted, failed, and unverified distinctly. A fallback must never pretend to have performed the original operation.

## 5. Model and provider routing
Choose by task constraints, not vendor preference:
1. Task type and required quality threshold.
2. Tool calling, structured output, context capacity, multimodal, coding and reasoning needs.
3. Privacy/data residency and user policy.
4. Actual tool access and execution permissions.
5. Availability, quota, latency, cost, and reliability.
6. Reproducible verification independent of model confidence.

Free tiers and catalogues change. Do not embed provider rankings, prices, quota numbers, model names, API URLs, or assumptions about free access in core skills. Re-check current runtime configuration when routing.

## 6. Portability and graceful degradation
- Skill loader unavailable: load the relevant SKILL.md as ordinary task instructions.
- Filesystem read only: produce a patch or file-level recommendations; do not claim changes were written.
- No shell/code execution: static review only; mark runtime checks unverified.
- No external network: operate on supplied/repository-local context and mark fresh external verification unavailable.
- No repository host integration: use local version control or prepare a human-executable patch/review package.
- No subagents: use explicit sequential roles and disclose reviewer independence limits.
- Context too small: checkpoint and transfer a concise handoff; do not silently truncate acceptance criteria.

## 7. Provider/IDE switching protocol
Use provider-switching-handoff. Save repository state, task contract, decisions, evidence, blockers, security constraints, and next safe action. On the receiving runtime, rediscover capabilities and verify the actual repository state before continuing. The receiving model must not trust a previous chat transcript over the current filesystem and git state.

## 8. Conformance checks
An environment is conformant only when it can:
1. Read the core skill files or receive their contents.
2. Produce a capability profile without inventing unavailable capabilities.
3. Preserve the task contract, safety constraints, and acceptance criteria.
4. Map abstract operations to real tools or explicit manual fallbacks.
5. Produce truthful verification evidence.
6. Export/import the session handoff without secrets.
7. Switch runtime/provider without losing repository state or bypassing approval gates.

## Non-goals
This architecture does not promise that every IDE loads every skill format, that every provider has the same models or tools, that free quotas remain stable, or that adapters share feature parity. Portability is achieved by explicit capability negotiation and stable task contracts—not by pretending environments are identical.
