---
name: external-tool-intake
description: Assess and onboard an external agent skill, plugin, MCP server, CLI, package, action or automation safely before downloading, installing, enabling or granting permissions.
license: MIT
metadata:
  version: "1.0.0"
  profile: specialist
  category: supply-chain
  risk: critical
---

# External Tool and Skill Intake

## When to Use
- Considering a third-party skill/plugin/agent/MCP server/CLI/package/action/workflow.
- A new network, filesystem, repository-host or cloud capability is needed.

## When Not to Use
- Built-in tools suffice and no third-party dependency is needed.

## Procedure
1. State the capability gap and why existing tools do not suffice.
2. Identify official upstream, maintainer and distinguish original from forks/similar names.
3. Pin immutable commit/release; a pin is reproducibility, not trust.
4. Inspect files in quarantine: scripts, binaries, symlinks, hooks, permissions, network endpoints, env vars, telemetry, data collection and destructive commands.
5. Verify licence, attribution and transitive dependency requirements.
6. Review vulnerabilities, maintenance, support and host compatibility.
7. Model read/write/network/user data/provider retention and credential scope.
8. Sandbox with synthetic data and no valuable secrets.
9. Compare benefits against security, operating cost and maintenance.
10. Wait for explicit approval before install, config or permission changes.
11. Record source SHA/version/digest/licence, tests, permissions, reviewer and uninstall path.
12. Re-review upgrades; do not auto-follow moving branches.

## Outputs
Provenance/licence record, code review, permission/data map, sandbox evidence, cost/maintenance, approval and rollback.

## Safety
Never run unreviewed remote scripts, hooks or binaries. Never send secrets to a third party without permission. Do not bypass access controls or rate limits.
