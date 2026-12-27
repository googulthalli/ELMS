---
name: environment-setup
description: Discover and reproduce the repository development, test and build environment using its actual manifests, lockfiles and documented commands.
license: MIT
metadata:
  version: "1.0.0"
  profile: core
  category: engineering
  risk: safe
---

# Environment Setup

## When to Use
- First time in a repository/worktree/container; toolchain unknown; local/CI differences occur.

## When Not to Use
- Environment verified for the exact checkout and unchanged.

## Procedure
1. Read repository instructions, manifests, lockfiles, runtime declarations, scripts, CI and containers.
2. Discover intended package manager/setup commands from repository evidence; never assume a language or command.
3. Check runtime/compiler versions and platform prerequisites.
4. Respect lockfiles; avoid undocumented global/floating installs.
5. Inspect setup scripts/hooks/remote installers before execution.
6. Use isolation; keep production credentials and personal home secrets out of test environments.
7. Run smallest safe smoke check, then repository-defined checks.
8. Record OS/architecture, tools, commands, exit codes and caveats.

## Verification
Distinguish installed, configured, tested and detected. Version check alone does not prove build success. Confirm tests do not target production/shared data.

## Outputs
Environment readiness and reproducible setup recipe.

## Stop Conditions
Stop on untrusted privileged scripts, secret exposure, global changes, production data or unknown licence/security terms.
