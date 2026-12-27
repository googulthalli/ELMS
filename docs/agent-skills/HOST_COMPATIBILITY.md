# Host Compatibility

## Portable layout
This repository stores skills under `.agents/skills/<skill-name>/SKILL.md`. Each skill has YAML frontmatter with a `name` and `description` and a Markdown instruction body.

## Important compatibility boundary
The Agent Skills file convention describes skill metadata and content; it does not guarantee that every host discovers the same directory or exposes the same invocation syntax. Check the installed host version and its official documentation. Do not treat a skill as active merely because files exist.

## Known directory conventions
- Codex: commonly discovers project skills in `.agents/skills/`.
- Gemini CLI: supports `.agents/skills/` as a workspace-level skills location in current documented releases; verify version behavior.
- GitHub Copilot: supports repository skill locations including `.agents/skills/` in supported clients.
- OpenCode: supports `.agents/skills/` compatibility alongside its native skill path in current releases.
- Claude Code: its native project skills location is `.claude/skills/`; copy or install there when targeting Claude Code specifically.
- Cursor: supports Agent Skills, but discovery behavior and supported paths can vary by release; use the installed version's documentation/settings to confirm.

## Invocation
A host may auto-select skills by description, expose a slash command, or provide a skill picker. Use the exact kebab-case skill name. Examples:
- `agentic-engineering-orchestrator`
- `repository-discovery`
- `security-privacy-review`
- `verification-loop`

Never assume an invocation token is universal across hosts.

## Manual host-specific installation
If the agent requires a different folder, copy the relevant skill directory intact to the host's documented project skill directory. Keep the skill's own folder and `SKILL.md`; do not flatten the skill body into a single generic instructions file. Preserve one canonical project guide to avoid conflicting directions.
