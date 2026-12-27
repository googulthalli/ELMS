# Session Handoff Packet

## Identity
- Project/repository:
- Task identifier/objective:
- Owner/status/priority:
- Updated timestamp/timezone:

## Repository state
- Working directory/repository identity:
- Branch/ref and base/current commit:
- Worktree status:
- Staged, modified, untracked, generated, committed and proposed paths:

## Task contract
- Outcome:
- In scope / out of scope:
- Acceptance criteria:
- Invariants and constraints:

## Decisions
| Decision | Rationale/evidence | Status |
|---|---|---|

## Completed work
- Action, path and evidence:

## Verification ledger
| Criterion/check | Exact command or method | Result | Evidence | Limitations |
|---|---|---|---|---|

## Blockers and uncertainty
- Known failures:
- Unverified checks:
- Open questions:
- External dependencies:

## Runtime capability profile
- Capability profile reference:
- Model/provider/gateway/runtime/interface (known facts only):
- Required and missing capabilities:

## Security and data constraints
- Sensitive data rules:
- Secret handling (never include values):
- External provider restrictions:
- Approval gates:

## Next safe action
One precise action, prerequisites and expected evidence.

## Do not do
Actions prohibited until approval or gate completion.

The receiving agent must rediscover the runtime, verify repository state, acknowledge the contract and stop conditions, then continue. This packet contains no credentials.
