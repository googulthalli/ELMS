# Universal Agentic Software Delivery Operating Model

Version 2.0.0 · Provider-neutral core · 2026-12-27

This is a capability-first operating model for engineering work across interchangeable models, inference providers/gateways, IDEs, agent runtimes, execution environments, tool integrations, and repository hosts. Core skills do not depend on a named AI vendor, a paid subscription, a particular editor, or one tool protocol.

## Core skill inventory
1. agentic-engineering-orchestrator — end-to-end coordination and governance.
2. agent-runtime-discovery — identify current runtime and verified capabilities.
3. model-tool-routing — choose models/tools by task fit, quality, privacy, and budget.
4. provider-switching-handoff — preserve continuity across providers, IDEs, sessions, and environments.
5. repository-discovery — evidence-based repository reconnaissance.
6. specification-contracts — requirements and acceptance contracts.
7. architecture-decisions — architecture tradeoffs and records.
8. task-planning — dependency-aware plans and gates.
9. environment-setup — reproducible toolchain setup.
10. tdd-implementation — test-first behavior development.
11. incremental-implementation — narrow and reviewable changes.
12. debugging-root-cause — causal defect diagnosis.
13. verification-loop — objective verification evidence.
14. code-review — adversarial change review.
15. security-privacy-review — threat and privacy assessment.
16. source-control-governance — host-neutral source-control governance.
17. change-request-workflow — generic review and integration workflow.
18. skillops — skill authoring, installation, validation, and evaluation.

## Start here
Use agent-runtime-discovery at the beginning of a new environment or after switching tools/providers. For substantial engineering tasks, then use agentic-engineering-orchestrator.

## Layer separation
Model ≠ inference provider/gateway ≠ agent runtime/harness ≠ IDE/interface ≠ execution environment ≠ tools/connectors. Each layer is replaceable and must be discovered independently.

## Compatibility
The directory format is a distribution convention, not a guarantee of host support. The current runtime must discover or be given the skill content. See HOST_COMPATIBILITY.md for optional environment-specific adapter notes. The core instructions remain independent of those adapters.

## Safety
Project instructions take precedence. Preserve user changes; use least privilege; protect secrets; require explicit authorization for irreversible operations; record evidence honestly.
