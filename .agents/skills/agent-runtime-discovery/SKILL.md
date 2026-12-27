---
name: agent-runtime-discovery
description: Discover the actual model, inference provider or gateway, agent runtime, IDE, execution environment, available tools, permissions, limits and skill-loading behavior before relying on them.
license: MIT
metadata:
  version: "1.1.0"
  profile: core
  category: runtime
  risk: safe
---

# Agent Runtime Discovery

## When to Use
- Starting work in a new IDE, agent harness, model provider, session, workspace, or execution environment.
- A task depends on file access, shell execution, browser/network use, tests, repository writes, MCP, ACP, subagents, or other tool capabilities.
- A previous agent claims a capability is available but the current session has not verified it.

## When Not to Use
- Continuing a task in the same verified session when no material capability or permission changed; use the existing capability profile and update only changed facts.

## Procedure
1. **Read project policy first.** Inspect repository instructions, task contract, data-handling constraints, and explicit owner restrictions before probing tools.
2. **Separate the layers.** Record independently: model; inference provider/gateway; agent runtime or harness; IDE/editor/interface; execution environment; tool integrations; and protocols/adapters. One product may combine multiple layers, but do not assume it does.
3. **Inspect model configuration only where visible.** Record the model identifier, provider/gateway, context window if exposed, supported input modalities, tool/function calling, structured output, reasoning controls, and current usage/budget constraints. Unknown means unknown.
4. **Probe capabilities safely.** Check repository read/write, filesystem listing, terminal/shell, code execution, test/build/lint/typecheck execution, network/package access, browser, source-control read/write, issue/change-request operations, artifacts, persistent state, subagents/parallelism, and session handoff.
5. **Record permissions and limits.** For each capability, use available, unavailable, restricted, or unverified. Include scope, evidence, limits, and a safe fallback. Product documentation or marketing claims are not proof that a feature is enabled in this session.
6. **Identify skill loading.** Determine whether the host natively scans the current skill directory, requires a different path, needs a reload/restart, supports manual invocation, or has no skill loader. Do not claim a skill is active merely because its files exist.
7. **Create or update the profile.** Use the installed CAPABILITY_PROFILE.template.yaml. Do not store API keys, cookies, private endpoints, tokens, or secret values.
8. **Set the operating route.** Select a model, runtime, and tools using model-tool-routing. Record any hard blockers before implementation begins.
9. **Re-run after switching.** Model/provider, IDE, runtime, session, machine, workspace, or permissions change triggers re-discovery for the capabilities the task depends on.

## Safe Probe Rules
- Prefer read-only checks first.
- Use a harmless temporary file only when write permission must be tested and the user/environment permits it; remove only the test file created by the probe.
- Never test secrets by printing them. Test only whether a credential reference is present/accepted using the approved interface.
- Do not run an untrusted install script, broad shell command, or destructive operation as a capability probe.

## Fallbacks
- No filesystem access: ask for user-controlled file sharing or provide a patch; never claim a repository edit.
- No shell/test execution: perform static review and mark runtime checks not run or unverified.
- No network: rely on supplied/local evidence and disclose that current external verification was unavailable.
- No source-host integration: use permitted local version control or prepare a human-executable review package.
- No subagents: use sequential role changes and disclose that reviewer independence is limited.
- No compatible skill loader: supply the selected SKILL.md as ordinary instructions or use the documented adapter route.

## Outputs
A concise capability profile; confirmed skill-loading status; permission and quota limits; safe fallbacks; required missing capabilities; and the recommended runtime/tool route.

## Stop Conditions
Stop before writes or other side effects when repository identity, permission scope, tool behavior, data handling, or skill-loading status is materially unclear. State the smallest missing fact or approval needed.
