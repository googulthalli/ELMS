# Session Handoff Packet

## Identity
- Project/repository: [owner/name or local path]
- Task: [short stable identifier and objective]
- Owner: [person/team]
- Status: [not started / in progress / blocked / ready for review / complete]
- Priority: [value]
- Last updated: [timestamp with timezone]

## Repository state
- Branch:
- Base/current commit:
- Worktree status:
- Staged paths:
- Modified paths:
- Untracked paths:
- Committed changes:
- Proposed but unapplied changes:

## Task contract
- Outcome:
- In scope:
- Out of scope:
- Acceptance criteria:
- Invariants and constraints:

## Decisions
| Decision | Rationale/evidence | Status |
|---|---|---|

## Work completed
- [Completed action, relevant path, and evidence]

## Verification ledger
| Criterion/check | Exact command or method | Result | Evidence/reference | Limitations |
|---|---|---|---|---|

## Blockers and uncertainty
- Known failures:
- Unverified checks:
- Open questions:
- External dependencies:

## Runtime capability profile
- Link to current capability profile:
- Model/runtime layers: [describe only what is known]
- Required capabilities:
- Missing/restricted capabilities:

## Security and data constraints
- Sensitive data rules:
- Secret handling: [never include secret values]
- External service/provider restrictions:
- Approval gates:

## Next safe action
[One precise next action, prerequisites, and expected evidence.]

## Do not do
[Actions prohibited until owner approval or a named gate passes.]

## Handoff acceptance
The receiving agent must rediscover the runtime, verify repository state against this packet, acknowledge the contract and stop conditions, and then continue. This packet contains no credentials and does not replace repository verification.
