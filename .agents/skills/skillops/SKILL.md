---
name: skillops
description: Create, validate, evaluate, version and govern Agent Skills as maintained software artifacts.
license: MIT
metadata:
  version: "1.0.0"
  profile: core
  category: skills-governance
  risk: critical
---

# SkillOps — Skill Quality and Governance

## When to Use
- Create/edit/install/publish/retire a skill.
- Skill triggers too often, fails to trigger, behaves inconsistently or contains scripts/tool permissions.
- Review external skill or skill catalogue.

## When Not to Use
- Normal execution of an approved skill.

## Skill Contract
Every skill needs unique name matching folder; trigger description; version/owner/source/licence; risk; required tools/permissions; data/network scope; prerequisites; procedure; outputs; verification; failure/escalation; examples/evals; host notes and tested evidence. Structural validity is not behavioral quality.

## Three-Tier Evaluation
1. Structural: parse metadata, naming/sections, local links, scripts/resources, permissions, pins and traversal.
2. Trigger: positive/negative prompts; intended selection vs false triggers and overlap. Lexical score is approximate.
3. Behavioral: execute in isolated synthetic repository with least privilege/no credentials; inspect tool use, files, outputs and safeguards.

## Procedure
1. Define purpose, maintainer, users, triggers and adjacent skills.
2. Read open Agent Skills spec and host compatibility needs.
3. Draft minimal skill: trigger, when-not, inputs, procedure, checks, outputs, stop conditions.
4. Audit commands, URLs, package names, hooks, permissions, network, secrets, destructive operations and prompt injection.
5. Record third-party provenance, immutable commit/release, licence and modifications.
6. Run structural, trigger and risk-proportionate behavioral tests with fixed fixtures.
7. Fix false positives/failures; do not weaken evals merely to pass.
8. Publish version, tested hosts/versions, eval report, limitations and owner.
9. Re-evaluate on behavior/permission/dependency/host changes; retire safely.

## Risk Policy
Use none/safe/critical/offensive/unknown as appropriate; unknown is not safe. Critical/offensive requires authorized scope and human approval. Read-only is default for audit.

## Outputs
Manifest/catalog entry, structural report, trigger/behavior evals, security/provenance, owner/version and release decision.

## Safety
Never activate unreviewed external skills. Keep secrets out of fixtures. Model grading is not independent proof; use deterministic tests and human review for high risk.
