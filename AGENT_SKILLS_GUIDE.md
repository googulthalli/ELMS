# Universal Agentic Engineering Skills Guide v1.1.0

Start every new environment with `agent-runtime-discovery`. For substantial engineering work, continue with `agentic-engineering-orchestrator`.

## Skill routing
- New model/provider/gateway/IDE/harness/session: `agent-runtime-discovery`.
- Model/tool route and budget: `model-tool-routing`.
- Switch providers, IDEs, harnesses or sessions: `provider-switching-handoff`.
- Unknown repository: `repository-discovery`.
- New behavior: `specification-contracts` → `task-planning` → `tdd-implementation` → `incremental-implementation` → `verification-loop` → `code-review`.
- Defect: `debugging-root-cause` → regression test → `verification-loop`.
- Security, migration, release or external-tool work: load matching specialist and obtain required human approval.

## Portability principle
Model ≠ inference provider ≠ gateway/router ≠ agent harness ≠ IDE/interface ≠ execution environment ≠ tools/protocols. Treat as replaceable layers. Skills describe procedures, safeguards and evidence requirements; they do not grant permissions or imply a host loaded a skill.

## Installation
Skills are under `.agents/skills/`. Supporting catalogues, adapter guides, workflows, templates, evaluations and validator are under `docs/agent-skills/`. Read `docs/agent-skills/INSTALL.md` and `HOST_COMPATIBILITY.md` before choosing a host path.

## Rules
Preserve existing work. Protect secrets. Verify tool capability before relying on it. Distinguish free chat, free API quota, free model weights, trial credits and local software. Do not merge, deploy, perform production migrations or make irreversible changes without owner approval. Report checks honestly.
