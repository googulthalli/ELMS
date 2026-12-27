---
name: accessibility-localization
description: Evaluate and improve inclusive user experience, accessibility, keyboard/screen-reader behavior, localization, internationalization, script rendering and content adaptation. Use when changing user-facing interfaces, documents, websites, mobile apps or multilingual behavior.
license: MIT
metadata:
  version: "1.0.0"
  profile: specialist
  category: ux
  risk: safe
---

# Accessibility and Localization

## When to Use
- Creating/changing user-facing interaction, visual content, navigation, forms, documents or multilingual behavior.
- Accessibility, keyboard use, screen-reader output, language, script/font shaping or locale-sensitive data is in scope.

## When Not to Use
- Backend-only changes with no user-visible impact, unless the contract affects accessible content or localized data.

## Procedure
1. Identify user tasks, supported devices/platforms, target languages/locales and applicable legal/product requirements.
2. Define the applicable conformance target (for web, WCAG version/level where appropriate); do not claim compliance from a score alone.
3. Check semantic structure, accessible names, headings, labels, focus order, keyboard operability, contrast, zoom/reflow, status/error announcements and motion preferences.
4. Test with automated tools plus manual keyboard and representative assistive technology checks. Include people with relevant lived experience where feasible for high-impact products.
5. Externalize user-facing strings. Check pluralization, date/time/number/currency formatting, text expansion, truncation, RTL direction, sorting/search and culturally variable conventions.
6. Verify Unicode, font fallback, shaping, glyph coverage, line breaking and export/rendering in each supported script and target platform.
7. Check forms and validation with localized error messages and programmatic relationships.
8. Record limitations and regression tests for critical journeys.

## Outputs
Accessibility/localization scope; test matrix; findings with severity; manual test evidence; supported locale/platform matrix; remediation and residual limitations.

## Safety
Do not infer that a language is correctly rendered because codepoints exist. Verify real glyph shaping and actual platform output. Do not claim certification or legal compliance without the relevant authorized review.
