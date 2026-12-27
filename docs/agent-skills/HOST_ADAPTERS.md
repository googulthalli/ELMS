# Optional Runtime and Tool Adapters

This is an optional registry for environment-specific integrations. Core skills do not depend on anything listed here.

## Adapter record format
For each adapter record:
- Adapter identifier and purpose.
- Runtime/interface and tested version range.
- Official documentation link and date checked.
- Skill discovery path and invocation translation, if supported.
- Available abstract operations and permissions.
- Known unsupported/restricted capabilities.
- Credential/data handling approach (never credential values).
- Manual fallback.
- Adapter version and test evidence.

## Adapter categories
1. **Agent runtime / IDE adapter:** skill loading, invocation, subagent support, context persistence.
2. **Model/provider adapter:** model catalogue metadata, context/tool capabilities, quota/budget visibility, endpoint configuration.
3. **Tool adapter:** filesystem, shell, browser, testing, API, or external-service operations.
4. **Repository-host adapter:** branches, change requests, checks, review comments, releases, and governance.
5. **Execution-environment adapter:** local machine, remote workspace, container, hosted runner, or sandbox constraints.

## Provider and interface examples
Users may switch among model providers, model gateways, model comparison services, IDE integrations, hosted coding agents, terminal agents, and local model runtimes. Treat named products—whatever the current catalogue includes—as adapter instances, not core dependencies. A provider/gateway and an IDE are different architectural layers and should not be conflated.

This file intentionally does not prescribe a permanent vendor list, model ranking, API endpoint, subscription assumption, or compatibility guarantee. Add a specific integration only when its current behavior has been tested and document its tested version.

## Validation
A new adapter must pass the conformance checks in UNIVERSAL_RUNTIME_ARCHITECTURE.md and must not change the core skill files to accommodate one product.
