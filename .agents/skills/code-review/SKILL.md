---
name: code-review
description: Review proposed changes for correctness, regression, maintainability, security, performance, accessibility, and missing tests with actionable evidence-based findings.
metadata:
  version: "1.0.0"
  category: review
---

# Code Review

## Objective
Find material defects and gaps before integration.

## Procedure
1. Read task contract and criteria.
2. Inspect full diff and relevant surrounding code.
3. Trace changed behavior through callers, data flow, errors, persistence.
4. Prioritize blocker/high/medium/low; focus on defects, not taste.
5. Check auth, validation, secrets, logging, races, resources, compatibility, migrations.
6. Assess tests and regression coverage.
7. Check accessibility/localization/operations where relevant.
8. Verify claimed test results where possible.
9. Report path/line, impact, reproduction/reasoning, correction.
10. State when no material findings and list test gaps.

## Guardrails
For high-risk changes, use an independent fresh-context reviewer. Do not approve based only on green CI or invent vulnerabilities without a plausible exploit path.
