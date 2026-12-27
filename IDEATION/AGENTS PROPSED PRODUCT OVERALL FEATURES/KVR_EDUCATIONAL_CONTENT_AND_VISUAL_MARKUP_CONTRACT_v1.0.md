# KVR Studies — Educational Content and Visual Markup Contract

**Document:** Structured educational authoring, visual language and rendering contract  
**Version:** 1.0  
**Date:** 28 December 2026  
**Status:** Proposed; owner approval and implementation verification required  
**Applies to:** External LLM authoring, XLSX/CSV imports, question bank, web learner experience, Android learner app and future print/PDF output  
**Related contracts:** [KVR Math Equation Content Contract](./KVR_MATH_EQUATION_CONTENT_CONTRACT_v1.0.md) · [KVR External LLM Authoring Prompt Module](./KVR_EXTERNAL_LLM_AUTHORING_PROMPT_MODULE_v1.0.md) · [KVR Zero-Budget Rendering and Hosting Strategy](./KVR_ZERO_BUDGET_RENDERING_AND_HOSTING_STRATEGY_v1.0.md)

---

## 1. Decision

KVR Studies will support **LLM-authored structured educational content with controlled visual markup and typed visual objects**.

External LLMs may author:
- Educational prose, equations, tables, examples, answer explanations and structured steps.
- Semantic emphasis and visual intent, such as key concept, definition, formula, worked example, exam alert, common mistake and memory aid.
- Charts, coordinate plots, geometric figures, number lines, Venn diagrams, family trees, flowcharts, data-interpretation visuals, non-verbal reasoning patterns and selected STEM diagrams through documented typed specifications.
- Content in Telugu, English or another explicitly selected language.

The LLM does not author the production application's CSS, React/Vue components, Android layouts, JavaScript, executable Python, arbitrary SVG, or runtime behavior. It writes against a **stable KVR authoring contract**. A trusted parser converts that source into a canonical content tree; KVR renderers then generate the presentation for each client.

This deliberately separates:
1. **Meaning and visual intent** — authored by an external LLM or human editor.
2. **Canonical content structure** — validated and stored by KVR.
3. **Visual design system** — controlled by KVR.
4. **Rendering output** — produced by trusted, versioned renderers.

The authoring contract is app-independent even though its semantic tags carry a KVR namespace. It must not mirror internal component names or implementation details.

## 2. Why allow HTML-like markup but not arbitrary HTML?

A controlled, readable markup language is useful for external LLMs and human editors. KVR should accept a narrow HTML-like vocabulary and convert it into a structured content tree. It must **not render imported markup directly**.

The accepted input is a documented subset of KVR Educational Markup. It may look like semantic HTML, but KVR parses it as content syntax.

### 2.1 Permitted semantic HTML-like elements

Inline:
- strong, em, u
- sup, sub
- code
- br

Block:
- p
- ul, ol, li
- blockquote
- table, thead, tbody, tr, th, td

Only documented attributes and nesting rules are accepted. Links, images, embedded media and downloadable resources use separate typed asset/reference fields and the approved media pipeline.

### 2.2 KVR semantic elements

The first authoring profile supports:

- kvr-callout with a required type and optional plain-text title.
- kvr-step and kvr-step-list for ordered solution/workflow steps.
- kvr-term for a defined term.
- kvr-highlight for semantic emphasis.
- kvr-visual for a typed, schema-validated visual payload.
- kvr-equation only where a block equation node is needed; TeX syntax and validation remain governed by the Math Equation Content Contract.

Illustrative source:

~~~html
<kvr-callout type="key-concept" title="Remember">
  <p><strong>Simple interest</strong> is calculated on the original principal.</p>
  <kvr-equation display="block">\[SI=\frac{P\times R\times T}{100}\]</kvr-equation>
</kvr-callout>

<kvr-callout type="common-mistake">
  Do not confuse principal with the total amount.
</kvr-callout>

<kvr-step-list>
  <kvr-step number="1">Identify the principal.</kvr-step>
  <kvr-step number="2">Substitute the rate and time.</kvr-step>
  <kvr-step number="3">Calculate and verify the unit.</kvr-step>
</kvr-step-list>
~~~

These are source-language elements, not application component names. Their allowed attributes and child content are fixed by the contract version.

### 2.3 Forbidden authoring content

Reject or flag:
- script, style, iframe, object, embed, form, input, video, audio and arbitrary custom elements.
- Event-handler attributes, inline CSS, arbitrary class names, arbitrary IDs, data URLs and unsafe URL schemes.
- JavaScript, executable Python, shell commands, package imports, macros that execute code, or instructions to fetch remote resources.
- Raw SVG/MathML/HTML supplied as trusted output. Visual objects must use typed KVR visual specifications.
- CSS hex colours, arbitrary CSS properties, arbitrary font names, arbitrary positioning or layout dimensions.
- Renderer-specific component names, React/Vue/Flutter/Android widget syntax, or code that assumes a particular client.

Unknown tags, attributes, namespaces, malformed nesting and over-deep markup produce row/field issues. Do not silently strip a meaningful block and continue as if the content were unchanged.

## 3. Semantic visual design system

### 3.1 LLM chooses a role, KVR chooses the appearance

An author may select semantic roles; the active KVR theme maps those roles to approved colours, backgrounds, borders, icons, spacing and typography.

Initial semantic role registry:

| Role/type | Intended meaning | Typical treatment |
|---|---|---|
| key-concept | Central idea that learners must understand | High-salience concept panel |
| definition | Formal meaning of a term | Definition panel |
| formula | Important equation or rule | Math-focused panel |
| worked-example | Solved example or derivation | Structured solution panel |
| solution-step | One step in a derivation | Numbered step treatment |
| exam-tip | Useful exam strategy or shortcut | Tip panel |
| common-mistake | Frequent misconception or trap | Caution panel |
| memory-aid | Mnemonic or recall support | Memory panel |
| warning | Important caution or condition | Warning treatment |
| note | Supporting explanation | Neutral note |
| data-insight | Important interpretation of a chart/table | Data annotation |
| comparison | Contrast between two or more concepts | Comparison treatment |
| question-stimulus | Shared passage/data/context | Stimulus panel |

The role registry is versioned. A renderer may map a role to different visual values under a future theme without rewriting the authored question.

### 3.2 Visual hierarchy rules for the external LLM

- Use colour to express instructional meaning, not decoration.
- Give each block one primary semantic role.
- Do not place every sentence in a coloured box.
- Reserve the strongest emphasis for a small number of key ideas.
- Use consistent treatment for repeated concepts.
- Do not use colour alone to communicate right/wrong, warning, category or sequence; include labels, icons or text.
- Maintain readable contrast in light and dark themes and in print-safe output.
- Do not reveal a correct answer in a learner's active exam view simply because its source markup uses a correct-answer semantic role. Display rules are controlled by the question state and test policy.
- Use animation only when it teaches a genuine process; respect reduced-motion preferences. Static output remains the default for exam questions.
- A theme setting belongs to the product/content presentation layer, not individual LLM-generated CSS.

### 3.3 Author controls versus theme controls

| Author/LLM may choose | KVR alone controls |
|---|---|
| Semantic role, callout type and content order | Actual hex colours and accessible palette |
| Whether a formula is inline or displayed | Fonts, line-height, spacing and responsive sizing |
| Chart type, data, labels and axis meaning | Rendering library, CSS, layout constraints |
| Figure type, objects, coordinates and labels | SVG/HTML generation, output dimensions and sanitisation |
| Step sequence and grouping | Component behavior, keyboard focus and navigation |
| Alt text and figure caption | Asset processing, cache policy and client-specific adapters |

## 4. Canonical content representation

The parser converts accepted markup to a versioned structured content document. Every field that can contain learner-facing content uses the same model: question stem, instruction, choices, stimulus, hint, solution, explanation and feedback.

A conceptual representation:

~~~json
{
  "schemaVersion": "kvr-content/1.0",
  "blocks": [
    {
      "type": "callout",
      "role": "key-concept",
      "title": "Remember",
      "children": [
        {
          "type": "paragraph",
          "children": [
            { "type": "text", "text": "Simple interest is calculated on the original principal." }
          ]
        },
        {
          "type": "math",
          "sourceFormat": "latex",
          "source": "SI=\\frac{P\\times R\\times T}{100}",
          "displayMode": "block"
        }
      ]
    }
  ]
}
~~~

This is an internal canonical representation, not a requirement that every author manually write JSON. For XLSX/CSV authoring, the published template may carry KVR markup in text columns and typed visual payloads in designated columns or companion sheets.

### 4.1 Content node types

P0 node types:
- paragraph, heading, list, list-item, quote, code-sample and table.
- callout, highlight, term-definition, step-list and step.
- math-inline and math-block, governed by the TeX contract.
- figure-reference and caption.
- chart, coordinate-plot, number-line, geometry-figure, venn-diagram, pattern-grid and sequence-diagram.
- equation-working, matrix/table, flowchart and tree-diagram where supported by the first-launch renderer profile.

The exact schema must enumerate field types, required fields, ranges, labels, default behavior, limits and compatibility version. Unknown node types are blocking errors, not arbitrary fallback HTML.

### 4.2 Provenance and version identity

Every parsed document and visual asset must retain:
- Original import artefact ID and file hash.
- Import row, column/field and expression/visual index.
- Template, parser and content-schema versions.
- Authoring batch/source metadata where supplied.
- Original markup or visual payload and the normalised canonical representation.
- Sanitisation/normalisation events and any manual edit.
- Renderer ID/version, configuration version and generated asset hash where rendering occurs.
- Reviewer and approval/version history.

The original upload is immutable. A rendered file is derived output and cannot replace the source content. Editing a published or used question creates a new immutable question version.

## 5. Typed visual specification system

A visual is not an arbitrary image or a Python script. It is a validated data object with a registered type and schema. Each renderer consumes only its supported schema.

### 5.1 Chart and data-interpretation specification

Support static:
- Bar, grouped bar, line, pie, histogram, scatter and frequency/ogive-style charts as justified by the initial exam corpus.
- Explicit categories, numeric series, units, axis labels, scale, legend and source note.
- Marked values, annotations, threshold lines and highlighted regions.
- Accessible title, caption and a text summary of the key data.

The LLM supplies chart meaning and data; the renderer computes geometry and layout. Numeric values are validated. The renderer must not silently change units, scales or values. For coordinate plots, expression strings pass through a restricted math-expression grammar and resource-bounded sampler; never pass an LLM string to Python eval.

### 5.2 Geometry and non-verbal reasoning

The core visual schema should describe a finite set of shapes and transformations:
- Point, line, ray, segment, circle, ellipse, rectangle, polygon, arc, angle, arrow and text label.
- Cartesian coordinates, grid positions, dimensions, rotation, reflection, translation, scale and supported colour-role references.
- Shape-sequence and matrix/pattern-grid cells with explicit object properties.
- Number-line marks, intervals, labels, inequality regions and arrows.
- Venn-set regions, overlap labels, family-tree nodes/edges, seating/layout grids, direction diagrams and ordered relation trees.

Do not let LLMs supply raw SVG path strings or executable drawing scripts in the initial profile. The trusted renderer maps validated primitives to SVG or a compatible raster output.

### 5.3 Mathematics and symbolic operations

- TeX/LaTeX source remains the equation interchange format.
- KaTeX remains the initial formula renderer in the separate math contract.
- SymPy may be evaluated as a trusted Python-side symbolic mathematics utility for approved operations, such as expression normalisation, algebraic transformations, exact arithmetic, differentiation/integration where appropriate and plot preparation.
- Any SymPy use must start from a restricted, validated expression grammar. Do not pass untrusted authored strings to Python eval or eval-based convenience parsers.
- Symbolic computation is an aid to review and generation; it is not a proof that the complete exam question, assumptions, derivation or answer key is correct.
- The authored TeX expression remains the source; calculated output must not silently replace it.

### 5.4 Graphs, trees and network reasoning

NetworkX can represent and analyse graph structures and compute useful layouts; its own documentation advises using dedicated tools for graph visualisation. Graphviz may serve as a layout/rendering adapter for supported graph/tree types. Record the Graphviz Eclipse Public License 2.0 and review distribution obligations before bundling it. NetworkX must not be mistaken for a full visual renderer.

### 5.5 STEM-specific extensions

The renderer registry can add specialised adapters when real syllabus content requires them:
- Schemdraw for electrical/electronic circuits, logic diagrams and timing/state-machine drawings.
- RDKit for chemistry molecule depictions and selected cheminformatics visualisations.
- Additional reviewed tools for physics, biology, geography, statistics or engineering diagrams may be registered later.

These are candidate capabilities, not a mandate to install every library at MVP 0. Each new dependency requires licence, maintenance, security, resource and output-format review.

## 6. Renderer and output policy

### 6.1 Renderer registry

Use a small renderer registry with an explicit interface:
- Renderer ID and version.
- Accepted visual node types and schema versions.
- Input validation and resource limits.
- Output formats and dimensions.
- Fonts/assets and licence inventory.
- Accessible name, caption and text alternative behavior.
- Error codes and deterministic output expectations.
- Regression fixture and version migration policy.

Do not build an unrestricted plugin marketplace or dynamically load arbitrary Python packages chosen by content authors.

### 6.2 Static first; interactive only where it has learning value

P0 default:
- Render static, vector-first figures for crisp phone/print display.
- Provide PNG/WebP fallback where a client cannot reliably display the approved SVG.
- Use HTML/MathML for mathematical expressions via the approved math adapter.
- Generate visuals during import, editorial preview or publication preparation, not on every learner request.
- Cache outputs against source payload hash plus renderer/config/font versions.

P1:
- Add interaction only where it teaches something: zoomable graph, adjustable geometry, animated process or learner-controlled data exploration.
- Interactions must be separately specified, keyboard-accessible and safe; an LLM cannot inject event handlers or arbitrary scripts.

### 6.3 Web and Android parity

- Both clients consume one canonical content schema and asset manifest.
- The same semantic roles map to equivalent visual design tokens on web and Android.
- Do not fork the authoring grammar by client.
- Test fonts, equation alignment, SVG compatibility, touch targets, zoom, dark mode, reflow and TalkBack behavior on representative devices.
- The website/app may use different native rendering adapters, but the content meaning and accepted node behavior must remain consistent.

### 6.4 PDF/print

The same source content should feed a dedicated PDF adapter. Test vector quality, embedded fonts, page breaks, figure captions, equation continuity and alt/accessibility information. A web/Android render passing does not prove PDF output quality.

## 7. Security and resource limits

- LLM-supplied content and visual payloads are untrusted data.
- No import-time execution of Python, JavaScript, shell commands, TeX macros, workbook formulas or embedded media code.
- No arbitrary remote URL fetching during rendering.
- Run visual generation in a restricted worker with no production secrets, no unnecessary network egress, bounded CPU/memory/time, input-size limits, output-dimension limits and temporary-file cleanup.
- Validate JSON types, numeric ranges, point counts, graph edge counts, nesting depth, text length, expression length and expected output size.
- Reject embedded script, foreignObject, event handlers, external SVG references and unsupported SVG/XML content.
- Generated SVG must be produced by trusted renderer code from validated primitives, then sanitised/validated before storage. Do not display arbitrary uploaded SVG inline.
- Raster fallbacks must be generated from the validated spec; do not use an external conversion service by default.
- Store source and output with hashes and renderer identity. Render errors must not silently replace a figure with misleading text.
- Dependencies must be pinned and reviewed; record their direct and transitive licences and security notices.

## 8. Editorial and instructional-quality requirements

Visual richness must support learning, not distract from it.

Reviewers should check:
- Visual is pedagogically necessary and accurately represents the question.
- Labels, units, axis ranges, legends, direction arrows and scale are correct.
- Diagrams do not unintentionally reveal an answer during an active test.
- A non-verbal pattern has a consistent rule and each option is rendered with equivalent geometry.
- A graph is mathematically consistent with the stated equation/data.
- Colour is not the only encoded signal.
- Telugu/English labels and mathematical notation are legible and do not overlap.
- Visual caption and alt text accurately describe the meaningful content without giving away a solution.
- Correct-answer and solution layers obey test result/solution-release policy.

## 9. MVP staging

### P0 — portable authored content and essential visuals

- Restricted semantic KVR markup for paragraphs, emphasis, lists, tables, callouts and solution steps.
- Design-token roles for definitions, concepts, formulae, worked examples, warnings, tips and common mistakes.
- Existing TeX contract for inline/display mathematics.
- Static charts, coordinate plots, number lines, simple geometry, Venn diagrams, trees/flowcharts and non-verbal pattern grids using validated schemas.
- Trusted local renderer adapters; accessible captions/alt text; safe SVG/raster output.
- Import-time validation, preview, manual correction, re-verification and versioned commit.

### P1 — deeper mathematical and STEM capability

- SymPy-backed trusted calculation/plot utilities with a restricted expression grammar and independent review.
- NetworkX/Graphviz graph and tree layouts after licence and deployment review.
- Schemdraw circuits/state/timing diagrams.
- RDKit chemistry molecule diagrams where the exam corpus needs them.
- Interactive plotting/geometry only after static content and learner evidence justify the extra complexity.
- Extended PDF figure and accessibility pipeline.

### Deferred

- Arbitrary LLM-generated HTML/CSS/JS/Python execution.
- User-authored macros, unrestricted TikZ/PGF execution or arbitrary TeX package loading.
- Remote rendering APIs, external paid diagram services and per-learner on-demand Python execution.
- Full animation/video generation and broad 3D/AR science content before validated demand.

## 10. Acceptance criteria

The visual authoring system is not production-ready until:

1. An external LLM can author a complete versioned XLSX/CSV without any KVR account, API or direct system access.
2. Supported markup parses into the canonical content structure; disallowed tags/attributes generate actionable field-level errors.
3. Semantic roles map to KVR theme tokens; no arbitrary authored CSS, colour values or app components are required.
4. Telugu/English paragraphs, inline TeX, display TeX, tables, callouts and solution steps render consistently in web and Android previews.
5. At least one fixture per enabled visual type passes payload validation, visual comparison, mobile reflow and output-integrity tests.
6. Graph/plot expressions cannot invoke arbitrary code or access files/network.
7. Visual generation is resource-bounded and does not run on every learner read.
8. The original workbook, markup, visual specifications and source hashes are preserved and auditable.
9. A reviewer can edit content/visual payloads, re-render, re-verify and inspect the learner preview before commit.
10. Historical published attempts retain the original content and render identity.
11. Screen-reader/TalkBack, colour contrast, zoom, print and supported-language checks are evidenced for the enabled nodes.
12. No support or compatibility claim is made for an untested visual node, library or client.

No implementation, dependency installation, renderer execution or runtime acceptance test is claimed by this specification change.

## 11. Official technical references

- [Matplotlib](https://matplotlib.org/) — open-source scientific plotting and vector/raster export.
- [Matplotlib licensing](https://matplotlib.org/stable/users/project/license.html) — BSD-compatible licensing basis.
- [SymPy plotting](https://docs.sympy.org/latest/modules/plotting.html) — 2D/3D plots, parametric and implicit plots using Matplotlib backend.
- [NetworkX drawing](https://networkx.org/documentation/stable/reference/drawing.html) — graph analysis and drawing interfaces; recommends dedicated visualisation tools for advanced graph visualisation.
- [Graphviz license](https://graphviz.org/license/) — Eclipse Public License 2.0.
- [Schemdraw](https://pypi.org/project/schemdraw/) — Python circuit/schematic, timing and flowchart drawing; MIT license shown on its package page.
- [RDKit overview](https://www.rdkit.org/docs/Overview.html) — BSD-licensed cheminformatics toolkit.
- [RDKit molecule drawing](https://www.rdkit.org/docs/source/rdkit.Chem.Draw.html) — PNG/SVG molecular depiction APIs.
- [KaTeX security](https://katex.org/docs/security) — safe handling of untrusted TeX.
- [MathJax accessibility](https://docs.mathjax.org/en/latest/basic/accessibility.html) — alternative math rendering and accessibility features.
