# Installation Record

## Target
- Repository: googulthalli/ELMS
- Default branch: main
- Operating model: 2.0.0
- Profile: universal core
- Date: 2026-12-27

## Canonical layout
- Core skills: .agents/skills/<skill-name>/SKILL.md
- Project entry guide: AGENT_SKILLS_GUIDE.md
- Operating docs and templates: docs/agent-skills/

## Universal core
18 provider-neutral skills. See SKILL_CATALOG.md. The core includes runtime discovery, model/tool routing, and provider-switch handoff. Source-control governance and change-request workflow use generic platform operations rather than one forge's API.

## Runtime requirement
Files in this repository are skill instructions, not a runtime or guaranteed plugin. Each environment must either discover the directory, be configured to load it, or receive selected skill content manually. Run agent-runtime-discovery at the beginning of each new environment.

## Existing repository safeguards
The repository was empty before the first installation. Version 2.0.0 supersedes the initial provider/host assumptions in v1.0.0. The core does not configure external providers, model IDs, IDEs, API keys, branch protection, workflows, secrets, or production settings.
