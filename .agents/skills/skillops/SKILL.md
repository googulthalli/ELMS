---
name: skillops
description: Create, install, validate, version, evaluate, compose, and maintain reusable agent skills with explicit scope, triggers, portability, and regression checks.
metadata:
  version: "1.0.0"
  category: skill-engineering
---

# Skillops

## Objective
Maintain skills as reliable reusable engineering assets.

## Procedure
1. Define one coherent capability and when it is needed.
2. Use kebab-case name and concise trigger description.
3. Include valid YAML frontmatter with name and description.
4. Structure body: objective, procedure, decision rules, guardrails, outputs, verification.
5. Keep instructions portable; document host-specific commands separately.
6. Use progressive disclosure for deeper references.
7. Avoid duplicate/conflicting skills; define precedence/composition.
8. Inspect target and existing instructions before install; select host-supported path.
9. Preserve user files; validate names, frontmatter, references, links, triggers.
10. Version, changelog, manifest, and regression test substantive changes.

## Guardrails
Positive trigger cases should select a skill; negative cases should not. Include behavioral and composition evaluations. Do not silently change stable behavior or remove relied-upon skills.
