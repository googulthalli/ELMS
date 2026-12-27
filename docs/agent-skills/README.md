# Universal Agentic Software Delivery Skills

Version 1.0.0 · Core profile · Installed 2026-12-27

This directory documents the portable core skills installed in `.agents/skills/`. The skills use the Agent Skills convention: one directory per skill with a `SKILL.md` containing YAML frontmatter and task instructions.

## Core profile

1. `agentic-engineering-orchestrator` — end-to-end work routing and governance.
2. `repository-discovery` — evidence-backed repository reconnaissance.
3. `specification-contracts` — precise requirements and acceptance criteria.
4. `architecture-decisions` — architecture tradeoffs and ADRs.
5. `task-planning` — dependency-aware task graphs and gates.
6. `environment-setup` — reproducible development setup.
7. `tdd-implementation` — test-first implementation.
8. `incremental-implementation` — narrow, reviewable changes.
9. `debugging-root-cause` — causal defect diagnosis.
10. `verification-loop` — acceptance evidence and checks.
11. `code-review` — adversarial change review.
12. `security-privacy-review` — threat and privacy assessment.
13. `github-governance` — repository policy and least privilege.
14. `github-pr-workflow` — safe pull request lifecycle.
15. `skillops` — skill authoring, installation, and evaluation.

## Start here
Use `agentic-engineering-orchestrator` for substantial work. For an unknown repository, use `repository-discovery` first. Explicitly invoke a specialist when its domain is central to the task.

## Host notes
The portable location used in this repository is `.agents/skills/`. Host discovery and invocation vary by agent product and version. Consult `HOST_COMPATIBILITY.md`; verify the host recognizes skills rather than assuming a folder path guarantees support.

## Safety
Project-specific instructions take precedence. Preserve existing work, protect secrets, use least privilege, and require authorization for merges, deployments, production migrations, and other irreversible operations.
