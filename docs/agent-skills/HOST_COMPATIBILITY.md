# Host Compatibility and Installation Matrix

**Research snapshot:** 27 December 2026. Paths/features change; recheck current official documentation and installed version.

## Compatibility is layered

Agent Skills defines portable instruction bundles (`SKILL.md`, required `name`/`description` and optional resources), not one universal discovery path or universal support for every field, hook, script or tool. Canonical skills in this pack are under `.agents/skills/`. Some runtimes discover this shared path; others use native folders; some IDEs only host an external agent. Keep one canonical copy unless a native mirror is required; test duplicate precedence.

## A. Documented/shared paths

| Runtime/agent | Project path | Qualification |
|---|---|---|
| Codex CLI/app | `.agents/skills/` | Documented shared location. |
| Google Antigravity | `.agents/skills/` | Documented shared path; `.agent/skills/` may be legacy-compatible. |
| Gemini CLI | `.gemini/skills/` and `.agents/skills/` | Native/shared workspace paths; use installed version's list/reload. |
| DeepSeek Harness | `.agents/skills/` | Agent Skills compatible; verify harness release/config. |
| Kilo Code/CLI | `.agents/skills/` or `.kilocode/skills/` / documented native location | Check current product/version. |
| Cursor | `.agents/skills/` or `.cursor/skills/` | Verify editor/CLI support in installed release. |
| Cline | `.cline/skills/` | Native workspace path; compatibility loaders vary. |
| GitHub Copilot | `.github/skills/` and supported shared paths | IDE, CLI, cloud agent and review surfaces differ. |
| Claude Code | `.claude/skills/` | Native project path. |
| OpenCode | `.opencode/skills/` | Native project path; shared paths depend on release. |
| JetBrains Junie | `.junie/skills/` and supported common directories | Verify exact IDE/CLI version. |

A documented path is not proof the current account, version or surface enabled skill loading. Check the host skill list/picker and conduct a harmless activation test.

## B. Other candidate agent targets

Examples: Amp, Antigravity CLI, AiderDesk, Autohand, Augment, Code Studio, CodeBuddy, Command Code, Crush, Deep Agents, Devin for Terminal, Dexto, Droid, Firebender, Goose, Grok Build, Kimi Code CLI, Kiro CLI, MiniMax Code, Mistral Vibe, Mux, OpenHands, Pi, Qoder, Qwen Code, Rovo Dev, Roo Code, Sarvam Code, Tabnine CLI, Warp, Zencoder, Zenflow and others. Their skill support/paths vary. Appearance in an installer list is not certification.

## C. VS Code is an editor, not one runtime

| Active agent | Candidate/documented path |
|---|---|
| GitHub Copilot | `.github/skills/` (check shared support on current surface) |
| Codex | `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Cline | `.cline/skills/` |
| Kilo Code | `.agents/skills/` or documented native path |
| Roo Code | Verify current docs/version |
| Continue | Version-specific rules/prompts; don't assume Agent Skills loader |

Other IDEs/editors include Visual Studio, VSCodium, JetBrains IDEs, Zed, Trae, Replit, Firebase Studio, Eclipse/Theia, Android Studio, Xcode, Neovim, Vim, Emacs and Helix. IDEs may host external CLI/ACP agents without native skill loading.

## D. Provider/gateway is separate

OpenRouter, Arena API, LiteLLM, Vercel AI Gateway, Portkey, Helicone, Cloudflare AI Gateway and first-party APIs supply inference routes, not automatic IDE integration, repo access, shell tools, skill loading or orchestration. Verify protocol/tool features independently.

## E. Verify actual discovery
1. Confirm exact runtime/version, not IDE brand alone.
2. Confirm path and `<skill-name>/SKILL.md`.
3. Inspect host skill list/picker or documented command.
4. Test harmless positive and unrelated negative triggers.
5. Verify tool permissions separately.
6. Re-test after upgrades/runtime changes.

## F. Manual fallback
Give the active agent the complete selected `SKILL.md` as ordinary instructions or use a reviewed project-instructions reference. Preserve contract/safeguards and record adapter method/limitations.

## Primary references
- Agent Skills: https://agentskills.io/specification
- Vercel Skills targets: https://github.com/vercel-labs/skills/blob/main/docs/agents.md
- Codex: https://developers.openai.com/codex/skills/
- Antigravity: https://antigravity.google/docs/skills/
- Gemini CLI: https://geminicli.com/docs/cli/using-agent-skills/
- DeepSeek Harness: https://github.com/DeepSeek-AI/DeepSeek-Harness
- Kilo: https://kilo.ai/docs/customize/skills
- Cursor: https://cursor.com/docs/skills
- Cline: https://docs.cline.bot/customization/skills
- Junie: https://junie.jetbrains.com/docs/agent-skills.html
- Copilot: https://docs.github.com/en/copilot/concepts/customizations/agent-skills
- Claude Code: https://code.claude.com/docs/en/skills
- OpenCode: https://opencode.ai/docs/skills/

Last reviewed 27 December 2026. Revalidate before product-specific installs.
