# Agent Skills Guide

This repository uses the Universal Agentic Software Delivery Skills core profile (v1.0.0), installed under `.agents/skills/`.

## How to invoke
Use the host's skill picker or slash-command interface and select the skill by its kebab-case name, for example `agentic-engineering-orchestrator`, `repository-discovery`, or `verification-loop`. Some hosts automatically select skills from the task description. Explicitly name a skill when you need deterministic routing.

## Start here
For substantial work, begin with `agentic-engineering-orchestrator`. It routes to discovery, contracts, planning, implementation, verification, review, security, and GitHub workflow skills as appropriate.

## Skill selection
- New or unfamiliar repository: `repository-discovery`
- Requirements/API/data behavior: `specification-contracts`
- Architecture and tradeoffs: `architecture-decisions`
- Multi-step execution: `task-planning`
- Development setup: `environment-setup`
- New behavior: `tdd-implementation` then `incremental-implementation`
- Defect diagnosis: `debugging-root-cause`
- Acceptance evidence: `verification-loop`
- Change assessment: `code-review`
- Security/privacy: `security-privacy-review`
- Repository policy: `github-governance`
- Pull request lifecycle: `github-pr-workflow`
- Creating or maintaining skills: `skillops`

## Composition patterns
- Feature: discovery → contracts → plan → TDD → incremental implementation → verification → independent review.
- Bug: discovery → reproduce/root cause → regression test → fix → verification → review.
- Repository rescue: discovery → risk register → architecture/contract decisions → staged plan → gated repairs.
- Release: verification → security review → PR workflow → explicit release authorization.

## Safety
Read project-specific `AGENTS.md` and other instructions before using these skills. Preserve user changes. Do not expose secrets. Do not merge, deploy, migrate production data, or make irreversible changes without required authorization. Report checks honestly.

See `docs/agent-skills/` for the catalog, workflows, templates, host notes, and validator.
