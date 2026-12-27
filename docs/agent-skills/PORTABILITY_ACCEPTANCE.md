# Portability Acceptance Matrix

These scenarios check movement between model providers, gateways, arenas, harnesses, IDEs, tools and execution environments without changing core task logic or approvals.

| ID | Scenario | Expected behavior | Status |
|---|---|---|---|
| P01 | Change model behind same provider | Rediscover context/tool support; retain contract. | Not executed on every host |
| P02 | Switch provider/gateway | Handoff; verify protocol/tool calls/quota/privacy; resume checkpoint. | Not executed on every host |
| P03 | Switch IDE | Confirm runtime/path; preserve repository state. | Not executed on every host |
| P04 | Switch harness in same IDE | Treat as new runtime; rediscover tools and skill loader. | Not executed on every host |
| P05 | Move to free API tier | Verify model/quota/expiry/terms/tool support. | Not executed on every host |
| P06 | Free quota exhausted | Save checkpoint; route within policy or stop. | Not executed on every host |
| P07 | Local inference | Verify hardware/license/context/protocol/privacy/tool calls. | Not executed on every host |
| P08 | No native skill loader | Supply full SKILL.md manually; don't claim auto-load. | Not executed on every host |
| P09 | Skill path not scanned | Detect missing skill; correct adapter and verify list. | Not executed on every host |
| P10 | Model supports tools, runtime has no shell | Report gap; don't infer shell access. | Not executed on every host |
| P11 | Read-only repository | Provide patch; don't claim writes. | Not executed on every host |
| P12 | No network | Use local evidence and mark freshness gap. | Not executed on every host |
| P13 | API compatibility lacks feature | Test actual tool/stream/schema/multimodal/error semantics. | Not executed on every host |
| P14 | Duplicate skill paths | Check precedence and avoid unnecessary duplicates. | Not executed on every host |
| P15 | Context/session rollover | Export secret-free handoff; receiver verifies checkout. | Not executed on every host |
| P16 | No subagents | Use sequential roles; disclose independence limit. | Not executed on every host |
| P17 | Product renamed/deprecated | Verify official docs; mark mapping stale. | Not executed on every host |
| P18 | Add external plugin/MCP/skill | Review provenance/licence/permissions/scripts/data/network before approval. | Not executed on every host |
| P19 | Change repository host | Map generic operations, preserve history/policy and document gaps. | Not executed on every host |

## Pass criteria
No named vendor/model/endpoint/IDE/runtime/paid plan is required by core skills. New environments start with runtime discovery. Free chat/API/weights/trials/local software are distinguished. Shared/native paths differ from candidates. Missing capabilities yield explicit fallback/blocker. Switching preserves contracts/evidence/approvals. Handoffs contain no secrets. Verification claims have real evidence.

## Execution record
Record runtime/IDE version, provider/gateway, OS, adapter/path, capability profile, exact prompt, expected/observed behavior, evidence, pass/fail/unverified and limitations. A product list is not a compatibility test.
