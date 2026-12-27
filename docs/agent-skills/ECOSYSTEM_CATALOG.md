# AI Engineering Ecosystem Catalogue

**Research snapshot:** 27 December 2026. Curated and extensible; not an exhaustive compatibility guarantee.

## Separate the layers
- Model publisher: develops/publishes a model.
- Inference provider: hosts/serves inference.
- Gateway/router: forwards requests to providers.
- Arena/evaluator: compares responses or publishes evaluations; may not provide an inference API.
- Agent runtime/harness: coordinates context, tools, edits, approvals and agent loops.
- IDE/editor: surface hosting one or more agent runtimes.
- Local inference engine: runs models on user hardware.
- Protocol/adapter: connects capabilities across layers.

Never infer one layer's capabilities from another. An API key does not grant repository or shell access. A free IDE does not make inference free. A free chat UI does not imply a free API.

## 1. Model publishers and first-party APIs
Examples: OpenAI, Anthropic, Google Gemini, DeepSeek, Z.ai/GLM, Alibaba/Qwen, Moonshot/Kimi, Mistral, xAI/Grok, Meta/Llama, Cohere, MiniMax, NVIDIA, Microsoft/Azure AI, AWS Bedrock, IBM, Baidu, ByteDance, Tencent, Xiaomi, StepFun, Huawei and Naver. Catalogues, IDs, availability, licence and API behavior change; check current official docs.

## 2. Hosted inference platforms
Examples: Groq, Cerebras, SambaNova, Together AI, Fireworks AI, DeepInfra, Novita AI, SiliconFlow, Hyperbolic, Nebius AI, Cloudflare Workers AI, Hugging Face Inference Providers, Replicate, fal.ai, Baseten, Modal, RunPod, Scaleway, OVHcloud, Nscale, Public AI, Featherless, WaveSpeed and NVIDIA NIM. Compare model access, quotas, latency, regions, privacy, protocols and billing.

## 3. Gateways, routers and proxies
Examples: OpenRouter, Arena API, LiteLLM, Vercel AI Gateway, Portkey, Helicone, Cloudflare AI Gateway, Kong AI Gateway, Eden AI and Unify. "OpenAI-compatible" or "Anthropic-compatible" does not ensure parity for tool calls, streaming, schema, multimodal, context, cancellation, usage or errors.

## 4. Model arenas and evaluation services
Examples: Arena.ai/LMArena, Artificial Analysis, Hugging Face leaderboards, OpenRouter rankings, LiveBench, EvalPlus, LM Evaluation Harness, Inspect AI, promptfoo, Ragas, Braintrust and LangSmith. An arena/leaderboard is not necessarily an inference API. Verify direct invocation, terms and current product.

## 5. Local inference engines
Examples: Ollama, LM Studio, llama.cpp, vLLM, SGLang, LocalAI, Jan, GPT4All, llamafile, text-generation-webui and Apple MLX. Local use has hardware, power, storage, setup, licence and maintenance costs; open weights are not automatically unrestricted.

## 6. Coding agents and harnesses
General/multi-provider: DeepSeek Harness, Kilo Code/CLI, Cline, Roo Code, OpenCode, Goose, Aider, OpenHands, Pi, Continue, Amp, AiderDesk, Crush, Dexto, Autohand, Augment Code and Tabby/Tabnine tooling.

First-party/ecosystem-tied: Codex CLI/app, Claude Code, Gemini CLI, GitHub Copilot CLI/agent, Amazon Q Developer, JetBrains Junie, Kiro CLI/IDE, Qwen Code, Kimi Code CLI, Mistral Vibe, MiniMax Code, ZCode, Devin/Devin for Terminal/Desktop, Factory Droid, Firebender, Qoder, Rovo Dev, Sarvam Code, Zencoder, Warp agent and Grok Build.

Other community/emerging: Code Studio, CodeBuddy, Command Code, Kimchi, Loaf, MCPJam, Mux, Posit Assistant, Qoder CN, Reasonix, Zenflow, Pochi and Deep Agents. Verify current status, support and paths.

## 7. IDEs, editors and workspaces
Google Antigravity IDE/App/CLI, VS Code, VSCodium, Visual Studio, Cursor, Windsurf/Devin Desktop, Kiro, Trae, Replit, Firebase Studio, Zed, JetBrains IDEs, Eclipse/Theia, Android Studio, Xcode, Neovim, Vim, Emacs and Helix. IDE support does not guarantee native `SKILL.md` discovery. VS Code can host multiple harnesses with different paths and capabilities.

## 8. Protocols and interfaces
- Agent Skills: portable instructions/resources; not runtime, permission or model API.
- MCP: tools/context/resources for compatible clients.
- ACP: editor/client-to-agent interoperability.
- A2A: agent-to-agent communication.
- LSP: editor-to-language-server intelligence.
- OpenAI Chat Completions/Responses, Anthropic Messages, Gemini API: provider API dialects, not guaranteed identical across implementers.
- CLI, JSON-RPC, HTTP, SSE and WebSocket: integration/transport mechanisms, not common permission models.

## 9. Free and local cost models
| Type | Meaning | Verify |
|---|---|---|
| Free chat | Free interactive UI | Does not imply API access |
| Free API quota | Limited inference | Account/model/region, reset, rate limits and data terms |
| Dynamic free model route | Selected no-cost gateway routes | Catalogue/availability can change |
| Trial/promo credits | Temporary balance | Expiry, billing activation and post-credit charges |
| Open weights | Downloadable weights under a licence | Commercial/redistribution restrictions and hardware |
| Free local software | No software licence cost | Hardware, power, maintenance and model licence |
| BYOK | User supplies provider key | Scope, budget, retention and privacy |

Never hardcode always-free access, rankings, price, quotas or model IDs in core skills. Do not send confidential data externally without permission.

## 10. Routing sequence
1. Identify task and quality threshold.
2. Discover runtime, provider/gateway, IDE, tools and permissions.
3. Apply privacy, approved-provider, quota, budget, protocol, context and modality constraints.
4. Select lowest-cost eligible route.
5. Verify exact required tool/API features.
6. Keep deterministic tests and review independent of model confidence.
7. Use provider-switching-handoff before changing environment.

## Maintenance
Use external-tool-intake before adding integrations. Record primary references/dates. Separate documented support from community candidates. Vendor lists are not compatibility promises.
