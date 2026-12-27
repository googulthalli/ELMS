---
name: agent-runtime-discovery
description: Discover the actual AI agent runtime, IDE or interface, execution environment, available tools, permissions, limits, and portability constraints before planning or performing work.
metadata:
  version: "2.0.0"
  category: runtime
---

# Agent Runtime Discovery

## Purpose
Establish what the current agent session can actually do. Never infer capabilities from a model name, provider, IDE brand, plan, or prior session.

## Distinguish the layers
Record these as separate concepts:
- **Model:** the model currently generating responses.
- **Inference provider or gateway:** the service/API routing model requests.
- **Agent runtime or harness:** the application coordinating prompts, tool calls, context, and agent loops.
- **User interface:** IDE, editor, terminal, desktop app, web app, or other entry point.
- **Execution environment:** local machine, remote workspace, container, sandbox, or hosted runner.
- **Tools and connectors:** filesystem, shell, code execution, browser, repository host, APIs, databases, and other integrations.
- **Protocol/adapter:** the mechanism used to expose a tool or skill to the runtime.
These layers may be supplied by different vendors and can change independently.

## Discovery procedure
1. Inspect the repository's own instructions and current task contract first.
2. Identify the current runtime and interface only from visible session metadata or documented configuration. Mark unknown values as unknown.
3. Test or inspect available capabilities without making destructive changes: repository/file read and write; shell or terminal execution; language-specific code execution; tests, build, lint, and type-check execution; network and package access; browser interaction; version-control read and write; issue/change-request operations; artifact upload/download; subagents, parallel execution, or delegation; persistent state and context handoff.
4. For each capability record: available, unavailable, restricted, or unverified; permission scope; interface/tool name; relevant limits; and safe fallback.
5. Inspect model/tool features only where exposed and relevant: tool calling, structured output, context capacity, multimodal input, reasoning suitability, latency, and cost/usage constraints. Do not invent benchmarks.
6. Identify provider/runtime-specific assumptions in the task or repository instructions. Isolate them behind a local adapter or mark them as blockers.
7. Produce a concise capability profile before starting work that relies on these capabilities.

## Capability profile
Use the field guide in docs/agent-skills/templates/CAPABILITY_PROFILE.template.yaml. Do not store API keys, cookies, tokens, private endpoints, or other secrets in the profile.

## Fallback behavior
- If file writes are unavailable, provide a patch or precise change proposal; do not claim files were changed.
- If shell/code execution is unavailable, perform static inspection and mark runtime checks unverified.
- If network access is unavailable, use repository-local sources and identify external checks not performed.
- If repository-host APIs are unavailable, use documented local version-control operations or prepare a human-executable handoff.
- If subagents are unavailable, conduct sequential reviews with explicit role changes and disclose that reviewer independence is limited.
- If a tool's permissions are unclear, use read-only inspection first and request required authorization before writes.

## Guardrails
A capability advertised by a product is not proof it is enabled in this session. A tool name is not proof of successful execution. Do not assume the same capabilities persist after changing provider, model, IDE, session, or workspace.
