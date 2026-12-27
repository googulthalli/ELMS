---
name: git-worktrees
description: Create and manage isolated Git worktrees for genuinely independent parallel tasks or fresh-context agent work.
license: MIT
metadata:
  version: "1.0.0"
  profile: specialist
  category: git
  risk: critical
---

# Git Worktrees

## When to Use
- Independent tasks can proceed against stable contracts.
- Agents need isolated directories or clean context for review/reproduction.

## When Not to Use
- One small task, shared-file edits, unstable interfaces or insufficient integration capacity.

## Preflight
1. Record baseline SHA and preserve dirty state.
2. Inspect task graph, shared files, generated files, migrations, lockfiles and dependencies.
3. Assign branch/worktree and exclusive file ownership per task.
4. Name one integration owner and verify independent testability.

## Procedure
1. Create worktrees using repository conventions and unique names.
2. Verify repository and baseline commit.
3. Give each worker its task contract, context pointers and commands.
4. Workers inspect status and stay within their branch/worktree.
5. Before integration update baseline deliberately; do not blindly reset worker branches.
6. Integrate one change at a time and run dependent checks.
7. Resolve semantic as well as textual conflicts.
8. Remove worktrees only after checking no uncommitted work/evidence remains.

## Outputs
Worktree/branch map, ownership, base SHAs, integration order, conflicts and cleanup record.

## Safety
Worktrees are not sandboxes and do not isolate secrets/network/OS access. Use containers/VMs and reduced credentials for untrusted agents. Never use destructive Git cleanup routinely.
