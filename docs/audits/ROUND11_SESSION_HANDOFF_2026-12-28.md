# Round-11 session handoff

**Repository:** `googulthalli/ELMS`  
**Product:** KVR Studies (web + Android)  
**Working branch:** `audit/round11-live-state-and-architecture-2026-12-28`  
**Base / audited branch:** `research/learnyst-competitor-product-features-2026-12-27`  
**Base / audited SHA:** `8950221ce6678e612112261c69ebd0e9aa5404ca`  
**Default branch:** `main` @ `7bc6daeea484d91a2ad0d8eb0d171aac1a7f08af`  
**Initial PR head:** `c0a11412b10725a6e29f1c3fc529492db13cae5f`. Subsequent documentation-only commits were added on this same working branch; the current full HEAD and compare counts are authoritative in live [PR #15](https://github.com/googulthalli/ELMS/pull/15).

## What changed

Documentation only:
1. Updated the current checkpoint at the top of `docs/audits/BUILDER_INSTRUCTIONS_FOR_CHATGPT.md` to Round-11 live state. Historical Round-7 to Round-10 material remains intact below the checkpoint.
2. Added `docs/audits/ROUND11_LIVE_STATE_AND_ARCHITECTURE_DECISION_REPORT_2026-12-28.md`.
3. Added [proposed ADR-0002](../adr/ADR-0002-proposed-kvr-studies-application-architecture.md), explicitly marked PROPOSED and not approved.
4. Added this handoff.

## Why

The live repository moved after earlier reports:
- PRs #8, #10, #11, #12 and #13 are now merged into research.
- PR #13 merge advanced research to `8950221ce6678e612112261c69ebd0e9aa5404ca`.
- PR #1 remains open/draft against main.
- Research is 135 commits ahead / 0 behind main; its recursive tree is 151 entries (104 blobs, 47 trees, zero submodules, not truncated).
- No app runtime manifests, Android project, API/web entry point, CI workflow or CODEOWNERS file was found in the tracked tree.
- Issue #5 remains open for the technical baseline. T5 remains NOT COMPLETE; T6 Phase B remains separately gated.

## Architecture recommendation (not approved)

Prefer a Django modular monolith + Django REST Framework + server-rendered-first web, with native Kotlin/Jetpack Compose Android clients using the same authoritative API. PostgreSQL 18 is the conservative database candidate. Do not introduce microservices, Redis/Kafka, separate SPA or hosting/payment vendor until a measured requirement and owner decision justify them. Exact versions and all consequential choices remain PROPOSED / OPEN.

## GitHub governance

The live ruleset #30651503 has zero required approvals and no named status checks; its bypass list includes always-bypass entries. It applies to the default branch only; research is unprotected. No direct ruleset-write capability is exposed in this session. A separate owner/admin issue is to track the required settings changes. No ruleset/CI/CODEOWNERS change was made.

## Verification boundary

GitHub metadata, refs, ruleset JSON, compare and recursive tree were read. No local checkout, app build, tests, skill validator, dependency scan, renderer, schema validator, security/accessibility scan or deployment was run. No application code, dependency, workflow, secret, permission, environment or infrastructure changed.

## Next actions

1. Review the Round-11 architecture recommendation and record explicit owner decisions in Issue #5 / ADRs.
2. Apply governance settings from the separate issue through GitHub owner/admin settings and verify on a test branch.
3. After S0 decisions, implement S1 only: minimal reproducible skeleton, health path, lockfiles and real checks.
4. Keep T5 incomplete and T6 Phase B blocked until its exact authorization and evidence gates are satisfied.
5. Keep PR #1 owner-controlled; do not merge to main.

This report is a checkpoint, not proof of shipment readiness.
