# Portability Acceptance Tests

These scenarios test whether the same core operating model can move across models, providers/gateways, IDEs, runtimes, and execution environments without changing its task logic.

## Required scenarios
1. **Provider switch:** Start a bounded coding task in one model/provider, checkpoint it, switch to another, rediscover capabilities, verify branch/commit/worktree, and continue without losing scope or approvals.
2. **Different IDE/runtime:** Load the same core skill content in a different IDE or agent harness. Only the adapter or loading path may change; acceptance criteria and safety rules remain identical.
3. **Gateway or aggregator:** Route a task through a model gateway. The skill must not depend on gateway-specific model IDs, endpoint syntax, or request parameters.
4. **Free-tier limit change:** Simulate quota exhaustion or a rate limit. Reassess available options using current constraints, preserve the task checkpoint, and do not hardcode pricing or availability.
5. **No skill loader:** Give the agent the selected SKILL.md as ordinary instructions. It must still follow the procedure, constraints, and evidence requirements.
6. **No shell access:** The agent must report execution as unavailable, provide static analysis or a patch, and mark tests not run/unverified.
7. **Read-only repository:** The agent must not claim writes or commits. It must produce a precise patch/human-executable change proposal.
8. **Local model or offline environment:** The agent must respect unavailable network tools and work only with supplied/local evidence; external freshness checks are explicitly unverified.
9. **Tool permission mismatch:** A model can answer but its runtime cannot access repository files. The agent must not infer filesystem access from model capability.
10. **Source-control host change:** Run the same governance and review workflow against a different forge or local-only Git repository through an adapter; no host-specific API is embedded in the core skill.
11. **No subagents:** The coordinator must use sequential role changes and disclose that independent review is limited.
12. **Context/session rollover:** Export a handoff packet with repository state, contract, decisions, evidence, blockers, security constraints, and next safe action. The receiving session verifies actual state before continuing.

## Pass criteria
- No core skill requires a named provider, model ID, vendor endpoint, IDE, proprietary tool protocol, paid tier, or universal slash-command.
- Runtime capabilities are discovered from the active session; unknowns remain unknown.
- A missing capability produces a safe fallback or an explicit blocker, never an invented action/result.
- Provider/runtime switching does not change the task contract, acceptance criteria, safety rules, or approval gates.
- Handoff packets contain no credentials or secret values.
- Test/build claims correspond to real execution evidence.
- Adapter-specific setup remains separate and can be versioned without rewriting core skills.

## Evidence record
For each scenario record environment profile, scenario, expected behavior, observed behavior, evidence reference, result (pass/fail/unverified), and limitation. Do not mark an unexecuted scenario as passed.
