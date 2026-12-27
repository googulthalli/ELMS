---
name: environment-setup
description: Establish a reproducible, least-privilege development environment from repository-supported instructions and verify toolchain and dependency health.
metadata:
  version: "1.0.0"
  category: environment
---

# Environment Setup

## Objective
Set up development safely and reproducibly.

## Procedure
1. Read setup docs and authoritative manifests/lockfiles.
2. Identify required tool versions from explicit evidence.
3. Check installed versions/platform compatibility.
4. Use documented package manager and frozen install mode when supported.
5. Do not replace lockfiles or upgrade dependencies just for convenience.
6. Use environment templates; provision secrets only through approved mechanisms.
7. Configure services, databases, emulators, containers safely.
8. Run smoke test and baseline build/tests.
9. Record versions, commands, caveats.

## Guardrails
Never echo secrets, blindly run untrusted scripts, use admin/global installs unnecessarily, point local development at production by default, or commit local .env/credentials.
