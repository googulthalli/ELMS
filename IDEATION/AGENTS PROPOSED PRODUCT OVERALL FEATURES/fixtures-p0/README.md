# KVR P0 Visual Fixture Pack — Phase A Authoring Only

**Status:** Specification/fixture inputs only. **NOT EXECUTED — OWNER AUTHORISATION REQUIRED.**  
**Tracking:** [ELMS issue #4 — T6](https://github.com/googulthalli/ELMS/issues/4)  
**Contract:** [KVR Educational Content and Visual Markup Contract](../KVR_EDUCATIONAL_CONTENT_AND_VISUAL_MARKUP_CONTRACT_v1.0.md)  
**Math contract:** [KVR Math Equation Content Contract](../KVR_MATH_EQUATION_CONTENT_CONTRACT_v1.0.md)  
**T5 register:** [Renderer/dependency/data licence register](../KVR_RENDERER_DEPENDENCY_AND_MAP_DATA_LICENCE_REGISTER_v1.0.md)  
**Date:** date unverified — fixture pack authoring timestamp not reconstructable

## 1. Authorisation boundary

This directory records deterministic fixture inputs and review criteria only. No dependency was installed, renderer invoked, smoke script executed, network request made, output asset generated, CI workflow changed, cloud service provisioned or client integrated.

Phase A authoring does not establish that the renderers work. Phase B remains blocked until the owner explicitly approves environment setup and execution in writing, and only after T5 identifies and approves the exact P0 dependency set.

## 2. Pack inventory

| Fixture ID | Subject | Input | Expected-output contract | Trace |
|---|---|---|---|---|
| MATH-001 | Mathematics | TeX block fixture | Valid source is preserved; expected mathematical text/glyphs present; no parser errors; invalid delimiter case blocks import | Math contract §5 and §8 |
| BIO-001 | Biology | Synthetic labelled cell/structure diagram using KVR semantic primitives | All declared labels and relationships appear; output is non-empty; no unsupported data claims | Visual contract §5.5, biology adapter |
| PHY-001 | Physics | Motion graph + vector/ray schematic data | Axis names/units match input; sample values dimensionally consistent; required vector directions explicit | Visual contract §5.5, physics adapter |
| GEO-001 | Geography | Bundled synthetic local GeoJSON polygons | Expected region IDs present; valid polygon geometry; legend labels match; projection/CRS explicitly identified; no tile/network access | Visual contract §5.5, geography adapter |
| HIS-001 | History | Synthetic dated and approximate-date events | Correct temporal ordering; approximate dates retain uncertainty; all event labels rendered | Visual contract §5.5, history adapter |
| POL-001 | Polity | Institutional/process graph | Node/edge IDs, direction, labels and counts match manifest; no implied legal authority beyond fixture facts | Visual contract §5.5, polity adapter |

## 2A. Committed fixture input files

The six inputs are now committed as individual, fixture-local JSON files, with a top-level [manifest](./manifest.json):

| Fixture | Input file | Coverage |
|---|---|---|
| MATH-001 | [MATH-001.json](./MATH-001.json) | Canonical display TeX, preserved source, parse-negative cases |
| BIO-001 | [BIO-001.json](./BIO-001.json) | Semantic cell schematic primitives, required labels, relationship checks |
| PHY-001 | [PHY-001.json](./PHY-001.json) | Displacement/time chart, SI units, force vectors and dimensional sanity |
| GEO-001 | [GEO-001.json](./GEO-001.json) | Two synthetic local GeoJSON polygons, CRS, legend and geometry cases |
| HIS-001 | [HIS-001.json](./HIS-001.json) | Exact-year and approximate-range chronology |
| POL-001 | [POL-001.json](./POL-001.json) | Synthetic process flowchart, directed edges, node/edge identity |

Each file declares `kvr-p0-visual-fixture/1.0`, synthetic provenance, required output assertions and negative cases. This fixture-local envelope is not a claim that the production KVR visual schema is implemented or frozen. Fixture authoring dates in the JSON files are marked `date unverified` because the original timestamps cannot be substantiated from retained history.

## 3. Determinism and provenance

All fixture content in this initial pack is synthetic, invented solely to exercise the structure of the renderer. It is not factual educational material and must not be copied into learner content as an authoritative example. No real people's data, external illustrations, map tiles or remotely retrieved data are included.

The numeric, label, region and event values are fixed in the fixture files. No random seed is currently required. If a later fixture introduces randomness, the seed and generator version must be recorded here before execution.

## 4. Expected-output checklist template

For every eventual renderer output, reviewer records:

- [ ] Input fixture ID and schema/contract version.
- [ ] Renderer ID, exact version, configuration version and relevant font/data version.
- [ ] Output format and dimensions or SVG viewBox conform to the fixture specification.
- [ ] File is non-empty and within a documented reasonable size bound.
- [ ] Required labels, values, units, graph elements, regions or event identities are present.
- [ ] No missing glyphs, parse errors, clipped labels, malformed geometry or incorrect ordering.
- [ ] Accessibility/text alternative or semantic metadata is retained where the contract requires it.
- [ ] Output provenance records source fixture hash and renderer/config identity.
- [ ] Offline constraint is satisfied: no external requests or runtime fetches.
- [ ] Result recorded as PASS / FAIL / BLOCKED / NOT RUN, with evidence path/hash and reviewer.

Exact pixel dimensions and byte-size ceilings are deliberately not invented in Phase A where the target renderer/runtime and output profile have not yet been approved. The owner/technical reviewer must set them from the contract and target format before Phase B.

## 5. Smoke-test plan — source-only specification

**Script status: NOT WRITTEN / NOT EXECUTED. OWNER AUTHORISATION REQUIRED.**

After written authorisation only:

1. Create an isolated clean environment using the repository-approved runtime and exact P0 dependencies recorded as approved in T5.
2. Disable network access for the test process; provide fixtures only from this directory.
3. Run one orchestrator that invokes each fixture through the import/publish-time renderer adapter.
4. Validate output existence, parse result, required text/labels, geometry/graph invariants, dimensions/viewBox and output size ceilings.
5. Record tool versions, command, exit code, fixture-level PASS/FAIL/BLOCKED/NOT RUN, output hashes and complete logs.
6. Fail the suite when a required fixture is skipped or any assertion fails. Record unsupported P0 capability as a named gap with a justified fallback; never silently skip.
7. Do not interpret smoke-test success as educational accuracy, accessibility certification, legal clearance or permission to integrate into learner clients.
8. Keep all work local and offline. No CI, cloud, web/Android or question-open-time rendering.

No executable command is prescribed yet because the repository's actual implementation runtime and approved renderer entry point have not been established by these documentation contracts.

## 6. Known gaps / constraints

- The KVR renderer contract is not a production implementation.
- The exact P0 library versions, font versions and build/runtime are not selected.
- The lightweight KVR SVG renderer's actual implementation/dependency set has not yet been proven from source code.
- Static Geography fixtures must use bundled synthetic GeoJSON or another exact T5-cleared dataset. OSM public tiles are prohibited for this P0 offline fixture pack.
- Biology P0 fixture is a labelled structural schematic, not a claim that Biopython renders anatomy.
- NetworkX is not the layout engine; use the KVR SVG path for this fixture unless Graphviz is separately cleared and selected.
- A passing visual output does not validate the underlying educational fact. Subject-specific content accuracy remains a separate human-reviewed gate.

## 7. Revision history

| Revision | Date | Summary |
|---|---|---|
| 1.0 | date unverified | Created Phase A fixture inventory, synthetic input descriptions, expected-output checklist and source-only smoke-test plan. No rendering or tests executed. |
| 1.1 | date unverified | Added six deterministic, fixture-local JSON inputs and a manifest with expected-output assertions, negative cases and explicit NOT RUN status; no renderer or smoke execution performed. |
| 1.2 | date unverified | Corrected a Biology negative-case mutation to match primitive IDs and made Geography choropleth class boundaries contiguous and unambiguous. No rendering or tests executed. |
| 1.3 | date unverified | Corrected fixture-to-contract and manifest-to-contract relative paths from fixtures-p0/ so every trace reference resolves to its parent-directory source document. No validation or rendering suite executed. |
