# Core Skill Catalog v2.0.0

| Skill | Use when |
|---|---|
| agentic-engineering-orchestrator | Coordinate substantial engineering work |
| agent-runtime-discovery | Entering a new runtime, IDE, provider, session, or execution environment |
| model-tool-routing | Choosing a model/tool combination under capability, privacy, or budget constraints |
| provider-switching-handoff | Switching providers, models, IDEs, agents, sessions, or machines |
| repository-discovery | Understanding a repository before edits |
| specification-contracts | Defining behavior, interfaces, and acceptance criteria |
| architecture-decisions | Choosing structural design and recording tradeoffs |
| task-planning | Decomposing multi-step work and dependencies |
| environment-setup | Setting up reproducible development tools |
| tdd-implementation | Adding behavior test-first |
| incremental-implementation | Implementing narrow change slices |
| debugging-root-cause | Diagnosing unexpected behavior |
| verification-loop | Proving acceptance criteria |
| code-review | Reviewing a change for defects |
| security-privacy-review | Assessing security, privacy, and abuse boundaries |
| source-control-governance | Governing local version control and hosted repositories |
| change-request-workflow | Reviewing and integrating changes on any supported forge or via patch |
| skillops | Authoring, installing, validating, or evaluating skills |

## Routing principle
Start with runtime discovery when the environment is new or changed. Use the orchestrator for broad work. Invoke narrow skills directly for bounded tasks. Do not run every skill on every task.
