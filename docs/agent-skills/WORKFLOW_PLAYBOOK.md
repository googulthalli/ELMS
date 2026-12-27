# Workflow Playbook

## New feature
`repository-discovery` → `specification-contracts` → `task-planning` → `tdd-implementation` → `incremental-implementation` → `verification-loop` → `code-review` → (security review if sensitive) → `github-pr-workflow`.

## Bug fix
`repository-discovery` → `debugging-root-cause` → regression test → `incremental-implementation` → `verification-loop` → `code-review`.

## Repository rescue
`repository-discovery` → risk register → `architecture-decisions` / `specification-contracts` → staged `task-planning` → gated implementation → `verification-loop` → independent review.

## Architecture change
`repository-discovery` → `architecture-decisions` → `specification-contracts` → migration/rollback plan → implementation → verification → security/reliability review.

## Security response
`security-privacy-review` → reproduce and scope → contain only with required authorization → implement mitigation → regression/security verification → incident/release documentation.

## Release
`verification-loop` → `security-privacy-review` when material → `github-pr-workflow` → release authorization → post-release verification.

## Operating rules
- Read repository instructions before applying generic guidance.
- Use fresh context for independent review of high-risk or broad changes.
- Never let parallel agents edit the same files concurrently.
- Keep task contracts, gate evidence, and decisions in repository artifacts.
- Do not claim unrun tests or unverified host compatibility.
- Merging, deployment, production migration, and destructive operations require explicit authorization.
