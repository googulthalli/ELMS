# Universal Agentic Skills Guide v2.0.0

## What this is
A provider-neutral engineering operating model. It is designed to work across different model backends, inference gateways, IDEs, agent runtimes, command-line tools, local/remote execution environments, and source-control hosts. It does not require a specific model vendor, subscription, IDE, tool protocol, or paid plan.

## Important: skills are instructions, not an execution runtime
A skill file describes a reusable capability and its trigger. The host application must still discover and expose it. Some environments support automatic skill selection; others require a picker, slash command, manual prompt, or adapter installation. No single invocation syntax works everywhere.

## Start every new environment with capability discovery
Read the repository instructions, then use agent-runtime-discovery. Record what this session can actually read, write, execute, test, browse, connect to, and delegate. Do not assume the next model or IDE has the same access.

## Core skills
- agentic-engineering-orchestrator — coordinates governed engineering work.
- agent-runtime-discovery — discovers current runtime, environment, tools, permissions, and limits.
- model-tool-routing — selects models, roles, and tools by capability, quality, privacy, and budget.
- provider-switching-handoff — preserves state when switching providers, models, IDEs, or sessions.
- repository-discovery — maps repository reality before editing.
- specification-contracts — makes requirements and acceptance testable.
- architecture-decisions — compares structural design alternatives.
- task-planning — builds dependency-aware task graphs and gates.
- environment-setup — establishes reproducible tooling.
- tdd-implementation — uses a test-first behavior loop.
- incremental-implementation — makes bounded, reviewable changes.
- debugging-root-cause — isolates causal defects.
- verification-loop — records objective acceptance evidence.
- code-review — searches for defects and regressions.
- security-privacy-review — evaluates threats and data handling.
- source-control-governance — governs version control and hosting neutrally.
- change-request-workflow — manages PR/MR/patch review generically.
- skillops — creates, versions, validates, and evaluates skills.

## Typical flows
### New feature
Runtime discovery → repository discovery → specification contract → task plan → model/tool routing → TDD → incremental implementation → verification → independent review → change-request workflow.

### Bug fix
Runtime discovery → repository discovery → root-cause debugging → regression test → narrow fix → verification → review.

### Provider or IDE switch
Safe checkpoint → provider-switching-handoff → change environment → runtime discovery again → compare actual repository state with the handoff → continue.

### Multi-agent work
Assign roles by responsibility: coordinator, implementer, reviewer, verifier. Parallelize only independent tasks with separate write ownership. If delegation is unavailable, use sequential role changes and disclose the review limitation.

## Portability model
- Core skills contain task logic and safety rules, not vendor endpoints or provider-specific instructions.
- Runtime adapters translate abstract operations to the tools actually available in a session.
- Provider/model catalogues, pricing, quotas, and authentication stay in user-controlled configuration, never in core skill text.
- Host-specific discovery folders and invocation commands belong in optional adapter documentation only.
- Repository state, contracts, decisions, and verification evidence are the continuity layer; chat history is not the source of truth.

## Where to look
- Skill catalogue and routing: docs/agent-skills/SKILL_CATALOG.md
- Runtime architecture and adapter contract: docs/agent-skills/UNIVERSAL_RUNTIME_ARCHITECTURE.md
- Optional environment-specific integration notes: docs/agent-skills/HOST_ADAPTERS.md
- Capability profile template: docs/agent-skills/templates/CAPABILITY_PROFILE.template.yaml
- Adapter profile template: docs/agent-skills/templates/ADAPTER_PROFILE.template.yaml
- Provider-switch handoff: docs/agent-skills/templates/SESSION_HANDOFF.template.md
- Portability acceptance tests: docs/agent-skills/PORTABILITY_ACCEPTANCE.md
- Workflow patterns: docs/agent-skills/WORKFLOW_PLAYBOOK.md

## Safety
Read repository-specific instructions first. Preserve user changes, protect credentials, respect data-handling constraints, and require authorization for merges, deployments, production migrations, and other irreversible actions. Mark unavailable checks as unverified; never manufacture evidence.
