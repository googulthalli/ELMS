---
name: dependency-evaluation
description: Evaluate whether to add, update, replace or remove a package/library/service dependency, checking provenance, license, maintenance, security, compatibility and total operating cost.
license: MIT
metadata:
  version: "1.0.0"
  profile: specialist
  category: supply-chain
  risk: critical
---

# Dependency Evaluation

## When to Use
Adding a package, SDK, framework, service or runtime; major upgrade; abandonment, vulnerability or licence issue.

## When Not to Use
Routine lockfile updates under a verified automated policy unless significant findings arise.

## Procedure
1. Confirm capability gap; check standard library, platform and existing dependencies.
2. Verify exact package identity, registry, publisher, release, integrity/digest and upstream owner.
3. Review licence and usage obligations; escalate ambiguity where material.
4. Review maintenance, releases, issue response and supported runtimes.
5. Inspect transitive dependencies, install hooks, binaries, network, permissions and data handling.
6. Check vulnerabilities and actual exploitability.
7. Compare alternatives for function, security, size, performance, portability, support, operation and exit cost.
8. Lock versions under repo policy and test build/runtime/package compatibility.
9. Record decision and update/retirement policy.

## Outputs
Decision record, version/digest, licence, vulnerability scope, alternatives, compatibility tests and maintenance owner.

## Safety
Do not install/run lifecycle hooks before provenance review. If registry/source checks are unavailable, mark assessment incomplete.
