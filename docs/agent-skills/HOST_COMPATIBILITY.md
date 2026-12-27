# Optional Host Adapters

## Core portability rule
Core skills are provider-neutral Markdown instructions. They do not call a vendor API, require a specific IDE, assume a proprietary agent loop, or depend on a particular tool protocol. A host adapter is only a discovery/invocation shim that makes the same skill content visible to a given environment.

## Distribution is not execution
The directory .agents/skills/ is the chosen canonical repository layout for this project. It is not a universal runtime. An environment may discover it natively, require a configured search path, use another directory, or not support skills at all. Validate actual discovery in the running environment.

## Adapter contract
An adapter may only translate:
- where skill files are discovered;
- how a skill is invoked or injected into a context;
- how abstract operations map to available filesystem, terminal, repository, browser, or external-service tools;
- how session state and handoff artifacts are persisted.
It must not alter the skill's acceptance criteria, safety rules, or task logic. If a runtime cannot implement an operation, it must report the capability gap rather than silently omit the requirement.

## Optional examples
Different coding environments and model services expose different skill formats, tool integrations, and invocation methods. Keep product-specific folder mappings, slash-command syntax, API configuration, model catalogue, cost data, and authentication instructions in a separate adapter profile maintained against current official documentation. These details are intentionally not part of the universal core and must not be treated as permanent.

## Adding an adapter
1. Name the target runtime/interface and supported version range.
2. Link to its current official skill/tool documentation.
3. Define the minimal discovery path and invocation translation.
4. Map only operations actually available in that environment.
5. State unavailable capabilities and manual fallbacks.
6. Test that the unchanged core skill content is discoverable and produces the same acceptance evidence.
7. Keep adapter release/versioning separate from the core operating model.

## No-adapter fallback
If no skill loader exists, the coordinator can read the selected SKILL.md and apply it as ordinary instructions. If filesystem or repository access is absent, provide the relevant task contract and files through a user-controlled secure mechanism. Do not claim automatic skill loading where it does not exist.
