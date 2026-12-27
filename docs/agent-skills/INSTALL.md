# Install Guide — Universal Agentic Engineering Skills Pack 1.1.0

## Select the runtime, not just IDE

Model provider, gateway, coding harness and IDE are separate layers. VS Code may host several agents with different skill directories. A model API key does not grant filesystem or shell access. Run `agent-runtime-discovery` in the active session.

Read `HOST_COMPATIBILITY.md` and current official docs. Prefer `.agents/skills/` when documented. Use native paths only when required and verified. Candidate mappings need activation tests.

## Requirements
- Python 3.9+ (standard library for validator/installer).
- Git repository for local installer.
- Write permission for selected paths.
- No model/provider key needed to install files.

## Source package installation

Extract source archive and run:

```bash
python scripts/validate_skills.py --root skills --evals evals/trigger-cases.json
python scripts/verify_manifest.py
python scripts/install_skills.py --help
# Dry-run first
python scripts/install_skills.py --repo /path/to/repository --host portable --profile full
# Apply only after review
python scripts/install_skills.py --repo /path/to/repository --host portable --profile full --apply
```

Full profile installs all 32 skills; core installs 18. `--only` / `--exclude` select subsets. Conflicting skill dirs are preserved unless `--replace-conflicts` is used; backups are created. Existing AGENTS.md and conflicting docs are not blindly overwritten.

## Root overlay

Full root overlay is laid out relative to repository root. It includes `.agents/skills/`, root guide/readme, docs, workflows, templates, evaluations and validator. Extract only into a clean or backed-up checkout; inspect conflicts first.

## Post-install verification
1. Run validator against installed skills.
2. Check exact inventory.
3. Confirm active host discovers path.
4. Invoke `agent-runtime-discovery` on a harmless task.
5. Test positive and negative trigger cases.
6. Check tools/permissions separately.
7. Record runtime/version and activation evidence.

## Clean update
Back up/commit user work. Compare inventories. Remove only superseded skills and pack-managed docs. Preserve unrelated specifications and data. Check links/scripts/workflows before deleting. Publish one reviewable commit and validate.

## Safety
Never store credentials in prompts/docs. Don't run production/destructive commands during installation. File presence is not runtime-discovery proof.
