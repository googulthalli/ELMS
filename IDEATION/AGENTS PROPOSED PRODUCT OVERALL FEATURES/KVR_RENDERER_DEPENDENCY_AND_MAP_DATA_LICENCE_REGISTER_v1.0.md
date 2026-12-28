# KVR Renderer, Dependency and Map-Data Licence Register

**Document:** Renderer, dependency, font, dataset and map-service register  
**Version:** 1.0  
**Revision:** 1.6 — corrected unverifiable historical dates and upgraded provenance for facts re-verified on 2026-12-27 UTC; no dependency approved  
**Date:** Date unverified — historical register creation time is not reconstructable from the retained evidence.  
**Status:** Draft register — no dependency, asset, service or distribution choice is approved by this document.  
**Parent tracking:** [ELMS issue #3 — T5](https://github.com/googulthalli/ELMS/issues/3)  
**Related PR:** [ELMS PR #1](https://github.com/googulthalli/ELMS/pull/1)  
**Applicable branch:** `research/learnyst-competitor-product-features-2026-12-27`

---

## 1. Purpose and decision boundary

This register records the candidate packages, tools, fonts, datasets and services named in the current KVR specification set. It is a supply-chain and compliance inventory, not a procurement decision, legal opinion, dependency lockfile or permission to install or execute anything.

**No package version is treated as selected or pinned unless verified for an exact release.** Where the contracts do not establish an exact version, this register says `TBD / not selected`. A licence stated in a proposal is a lead for verification, not conclusive evidence for the exact package release, transitive dependency, bundled asset or intended distribution method.

### Status vocabulary

- **Not assessed:** exact upstream artefacts and obligations have not yet been checked.
- **Evidence needed:** authoritative release/licence/asset evidence still has to be attached.
- **Owner decision required:** a material legal, distribution, attribution, service or cost decision must be made by the owner.
- **Approved:** may be entered only after the named owner has recorded an explicit decision and its evidence. No entry is approved in this initial register.

## 2. Required fields and runtime invariant

Every candidate needs: exact component/source; selected version and pin state; canonical upstream identity; exact licence evidence; role; phase; runtime surface; redistribution/asset obligations; data/service restrictions; security/operations implications; and owner approval decision, approver, date and evidence.

**Runtime invariant:** candidate renderers are considered only for local or batch generation during content import/publication preparation. No renderer, scientific computation, map service or external dependency may execute when a learner opens a question. Outputs are versioned static assets; source data and renderer identity remain traceable.

## 3. Candidate register

| Candidate / source | Version / pin status | Candidate licence lead (not verified for a selected release) | Role | Phase | Runtime surface | Obligations / evidence still required | Owner approval |
|---|---|---|---|---|---|---|---|
| KaTeX | Upstream v0.19.4 tag/release verified (2026-12-27); candidate only, not KVR-selected or pinned | MIT verified in v0.19.4 package.json and LICENSE; bundled font assets are assessed separately | TeX renderer | P0 candidate | Local/batch import or publication preparation | GitHub release artifact SHA-256 and source tag recorded in §3.1; npm registry archive integrity and final bundle policy still pending | No; technical and owner selection required |
| KaTeX bundled fonts/assets | v0.19.4 source tree inspected; 60 font files in TTF/WOFF/WOFF2 formats | No per-font licence file identified in the font directory or font-generation README; MIT code licence is not assumed to cover font assets | Font/render assets | P0 candidate | Bundled static render assets | Trace each font family's source/licence; confirm embedding, subsetting, redistribution and notices before bundling | No; evidence incomplete |
| Matplotlib | Upstream v3.11.2 tag/source release verified; candidate only, no target wheel selected | Source states Matplotlib License Agreement; PyPI classifier says Python Software Foundation License. Do not relabel as BSD or assign an SPDX ID without review | Static chart/plot renderer | P0 candidate | Local/batch import/publication worker | PyPI sdist SHA-256 and provenance, signed tag and exact runtime/build constraints recorded in §3.1; target wheel and transitive resolution pending | No; owner selection after target runtime |
| commander.js | 15.0.0 resolved in KaTeX v0.19.4 pnpm lock; KaTeX package declares ^15.0.0 | MIT verified at upstream v15.0.0 package.json and LICENSE | KaTeX npm package direct dependency (CLI support; runtime necessity for KVR must be assessed) | P0 package dependency | Package install/build; may not be needed in a custom client bundle | Lock integrity SHA-512 recorded in §3.1; Node engine >=22.12.0; no Node runtime selected for KVR | No; include only if required by chosen package path |
| Matplotlib — contourpy | Upstream requirement >=1.0.1 in v3.11.2; exact resolution TBD | Not assessed at an exact release | Direct runtime dependency | P0 dependency chain | Local/batch | Exact package release, registry digest, licence, native/transitive chain and supported runtime required | No; evidence needed |
| Matplotlib — cycler | Upstream requirement >=0.10 in v3.11.2; exact resolution TBD | Not assessed at an exact release | Direct runtime dependency | P0 dependency chain | Local/batch | Exact package release, registry digest, licence and transitive chain required | No; evidence needed |
| Matplotlib — fontTools | Upstream requirement >=4.28.2 in v3.11.2; exact resolution TBD | Not assessed at an exact release | Direct runtime dependency / font processing | P0 dependency chain | Local/batch | Exact package release, registry digest, licence and font-processing data/asset obligations required | No; evidence needed |
| Matplotlib — kiwisolver | Upstream requirement >=1.3.1 in v3.11.2; exact resolution TBD | Not assessed at an exact release | Direct runtime dependency / layout solver | P0 dependency chain | Local/batch | Exact package release, registry digest, licence and native wheel compatibility required | No; evidence needed |
| Matplotlib — NumPy | Upstream requirement >=1.25 in v3.11.2; exact resolution TBD | Not assessed at an exact release | Direct runtime dependency / numerical array layer | P0 dependency chain | Local/batch | Exact package release, registry digest, licence, BLAS/runtime build and native wheel compatibility required | No; evidence needed |
| Matplotlib — packaging | Upstream requirement >=20.0 in v3.11.2; exact resolution TBD | Not assessed at an exact release | Direct runtime dependency / metadata utility | P0 dependency chain | Local/batch | Exact package release, registry digest, licence and transitive dependencies required | No; evidence needed |
| Matplotlib — Pillow | Upstream requirement >=9 in v3.11.2; exact resolution TBD | Not assessed at an exact release | Direct runtime dependency / raster image I/O | P0 dependency chain | Local/batch | Exact package release, registry digest, licence, native codec build and bundled codec obligations required | No; evidence needed |
| Matplotlib — pyparsing | Upstream requirement >=3 in v3.11.2; exact resolution TBD | Not assessed at an exact release | Direct runtime dependency / parser | P0 dependency chain | Local/batch | Exact package release, registry digest, licence and transitive dependencies required | No; evidence needed |
| Matplotlib — python-dateutil | Upstream requirement >=2.7 in v3.11.2; exact resolution TBD | Not assessed at an exact release | Direct runtime dependency / date utilities | P0 dependency chain | Local/batch | Exact package release, registry digest, licence and tz/data obligations required | No; evidence needed |
| Matplotlib source-build — meson-python | Upstream build requirement >=0.13.2, excluding 0.17.x; exact resolution TBD | Not assessed at an exact release | Build-time dependency (only when building from source) | P0 source-build chain | Build environment only | Exact package release, registry digest, licence and build backend provenance required | No; not required if approved wheel path is used |
| Matplotlib source-build — pybind11 | Upstream build requirement >=2.13.2, excluding 2.13.3; exact resolution TBD | Not assessed at an exact release | Build-time dependency (only when building from source) | P0 source-build chain | Build environment only | Exact package release, registry digest, licence and native compilation implications required | No; evidence needed |
| Matplotlib source-build — setuptools_scm | Upstream build requirement >=7 and <10; exact resolution TBD | Not assessed at an exact release | Build-time versioning dependency (only when building from source) | P0 source-build chain | Build environment only | Exact package release, registry digest and licence required | No; evidence needed |
| Matplotlib bundled fonts and PDF metrics | v3.11.2 source tree inspected | Mixed: DejaVu/Bitstream Vera + Arev notices; STIX OFL 1.1; Adobe PDF core font metrics terms; Computer Modern and LastResortHE still unreviewed | Font assets and font metrics | P0 candidate assets | Bundled render worker / generated static output | Preserve notices; respect font reserved names, no stand-alone font sale; retain Adobe readme with AFM; complete remaining asset-level review before distribution | No; evidence incomplete |
| KVR-controlled SVG primitive renderer | No implementation version or source identified in this repository | Internal licence/provenance cannot be audited until implementation source is located | Renderer | P0 required capability, implementation absent here | Intended local/batch | Current ELMS tree contains KVR specifications and the agent-skills pack, but no KVR app source, runtime manifest or SVG renderer implementation; dependency graph and build/security checks are therefore BLOCKED | No; technical owner must identify/establish implementation repo |
| Biopython | TBD / not selected | Biopython License Agreement; file-level notices may differ | Data parsing / bioinformatics only | P1 selective | Local/batch data preparation | Exact release and per-file licence review; never classify as a general anatomy renderer | No; evidence needed |
| DNA Features Viewer | TBD / not selected | MIT lead | DNA sequence-feature plot renderer | P1 selective | Local/batch | Exact release, Matplotlib integration, output and asset attribution | No; evidence needed |
| ETE Toolkit | TBD / not selected | GPL-3.0 lead; verify exact distribution | Phylogenetic / hierarchy tree renderer | P1 conditional | Local/batch | GPL distribution/linking analysis for KVR's actual deployment and packaging model | **No; explicit owner/legal sign-off required** |
| RDKit | TBD / not selected | BSD-family lead; verify exact distribution and files | Chemistry / molecular data processing and depiction | P1 selective | Local/batch | Exact build, native components, platform wheels, third-party data and depiction asset terms | No; evidence needed |
| PyVista | TBD / not selected | MIT lead; verify exact release | 3D scientific visualisation renderer | P1 optional; P2 only if interactive/advanced | Local/batch asset generation | VTK/native binaries, footprint, supported platforms, asset and runtime implications | No; evidence needed |
| VTK (PyVista dependency) | TBD / not selected | Verify exact VTK release and notices | Native rendering dependency | P1/P2 conditional | Isolated local/batch worker | Native libraries, bundled notices, security/support/platform and redistribution obligations | No; evidence needed |
| SciPy | TBD / not selected | BSD-3-Clause lead | Numerical/scientific computation; not a renderer | P1 | Local/batch data preparation | Exact release, compiled wheels, BLAS/LAPACK and transitive notices | No; evidence needed |
| SymPy | TBD / not selected | BSD-3-Clause lead | Symbolic computation; not a renderer/correctness oracle | P1 | Local/batch validated expressions | Restricted grammar; no untrusted eval; exact release and notices | No; evidence needed |
| Schemdraw | TBD / not selected | MIT lead | Circuit/schematic renderer | P1 | Local/batch | Exact release, optional extras, export dependencies and notices | No; evidence needed |
| Manim Community | TBD / not selected | MIT lead | Animation/video renderer | P1/P2 (deferred unless justified) | Offline batch only | FFmpeg/LaTeX/media-tool chain, native deps, CPU/storage cost and output assets | No; evidence needed |
| VPython / Web VPython | TBD / not selected | CC BY 4.0 lead stated by proposal; verify project/package distinction | Interactive 3D runtime / visualisation | P2 selective | Not in learner runtime until approved; explore only as separate candidate | Verify software licence vs docs/examples/generated assets; attribution and client security/performance | **No; explicit owner decision required** |
| GeoPandas | TBD / not selected | BSD-3-Clause lead | Vector GIS data processing | P1; selected static-map subset may be P0 | Local/batch | Fiona/Pyogrio, Shapely, GEOS and other dependency chain; data provenance | No; evidence needed |
| Cartopy | TBD / not selected | BSD-3-Clause lead | Projection and map plotting adapter | P1; selected static-map subset may be P0 | Local/batch | PROJ, Natural Earth downloads/data, CRS correctness and transitive dependencies | No; evidence needed |
| Shapely | TBD / not selected | BSD-3-Clause lead | Geometry processing; not a map dataset | P1 | Local/batch | Exact Shapely and GEOS versions/licences, binary wheels and notices | No; evidence needed |
| GEOS | TBD / not selected | LGPL-2.1 lead in strategy document; verify release | Native geometry dependency | P1 | Local/batch | Exact version, linking/bundling method and LGPL obligations | No; evidence + owner decision |
| pyproj | TBD / not selected | Verify exact release | Coordinate transformation library | P1 | Local/batch | PROJ dependency, database/data files, licence and bundling | No; evidence needed |
| PROJ | TBD / not selected | Verify exact release | Native CRS/projection dependency and data | P1 | Local/batch | Exact binary/database versions, EPSG/data terms and notices | No; evidence needed |
| Rasterio | TBD / not selected | Verify exact release | Raster processing; not a renderer by itself | P1 | Local/batch | GDAL, native wheels, driver set, datasets, licence and redistribution | No; evidence + owner decision |
| GDAL | TBD / not selected | Verify exact release and build configuration | Native geospatial dependency/toolkit | P1 | Local/batch | Licence, native packaging, enabled drivers, transitive libs and notices | No; evidence + owner decision |
| Folium | TBD / not selected | MIT lead | Python wrapper producing Leaflet browser maps | P1; network-dependent unless static self-contained assets proven | Static published asset, never remote runtime dependency by default | Leaflet/JS/CSS assets, tile providers, external requests, data licences | No; evidence needed |
| Leaflet | TBD / not selected | BSD-2-Clause lead; verify | Browser mapping library | P1 | Bundled static assets only if approved | Exact JS/CSS version, plugins, notices and tile-service terms | No; evidence needed |
| Natural Earth datasets | Exact dataset release/scale TBD | Public-domain claim often applies; verify exact dataset/version | Bundled map data | P0 candidate for offline fixtures | Bundled local data for batch render | Source release, public-domain/terms evidence, scale, generalisation, notices and derived-data provenance | No; evidence needed |
| OpenStreetMap data | Extract date/region TBD | ODbL 1.0 lead; verify actual extract/source | Map dataset | P1 conditional | Local/batch only with explicit data governance | Attribution, database vs produced-work obligations, share-alike analysis and source lineage | **No; explicit owner decision required** |
| OpenStreetMap public tile service | Live service; no package version | Tile usage policy, distinct from ODbL database licence | Hosted tile service | Deferred / network-dependent | Not used for P0 fixtures; no offline tile cache or bulk retrieval | Visible attribution; comply with current tile usage policy; no bulk download/offline prefetch; provider policy can change | **No; explicit owner decision required** |
| Graphviz | TBD / not selected | EPL-2.0 lead in strategy; verify exact release | Graph layout/rendering engine | P0 simple diagrams proposed; packaging review required | Local/batch | Native binaries, plugins, fonts, executables, packaging and exact licence notices | No; evidence + owner decision |
| NetworkX | TBD / not selected | BSD-3-Clause lead | Graph data structures and algorithms; not layout engine | P0/P1 as needed | Local/batch | Exact release; graph algorithm role only; pair with KVR SVG or Graphviz for layout | No; evidence needed |
| Plotly.py | TBD / not selected | MIT lead | Interactive chart authoring/renderer | P1 selective | Static/batch export preferred | Plotly.js and bundled assets, licence, browser runtime, external resources and output distribution | No; evidence needed |
| Kaleido | TBD / not selected | Verify exact release licence and maintenance status | Plotly static-export component | P1 conditional | Local/batch export | Exact browser/export engine, supported versions and bundled asset notices | No; evidence + owner decision |
| Chrome / Chromium (Kaleido runtime) | TBD / not selected | Distribution/build-specific; verify | Browser runtime dependency | P1 conditional | Isolated local/batch worker | Browser binary provenance, licence/NOTICE, security patching, sandboxing and redistribution model | No; evidence + owner decision |
| CairoSVG | TBD / not selected | LGPL-3.0 lead in strategy; verify exact package release | SVG conversion renderer | P1 output adapter | Local/batch | LGPL obligations, Python deps, Cairo native libraries, output handling | No; evidence + owner decision |
| Pillow | TBD / not selected | Verify exact release (PIL licence family) | Raster image processing | P0/P1 only if implementation requires | Local/batch | Exact licence, native codec build options and transitive notices | No; evidence needed |
| Fonts beyond KaTeX bundle | Exact font family/file/version TBD | Per-font licence; never infer from family name | Typography assets | P0/P1 as required | Bundled static rendering assets | Embedding, redistribution, subsetting, modification, app bundling and notice requirements | No; evidence needed |
| Python runtime and packaging toolchain | Actual repo/runtime TBD | Runtime/tool-specific | Runtime and build dependencies | Per phase | Build/import worker only | Version, distribution licence, security updates, lockfile and reproducibility | No; technical owner decision |
| Local GeoJSON fixtures / other subject datasets | Exact file provenance TBD | Per dataset | Synthetic/third-party data | P0 fixture pack | Bundled offline fixture inputs | Per-file origin, licence, attribution, modification and data correctness | No; evidence needed |

### 3.1 P0 upstream evidence snapshot — original observation date unverified

This section records source evidence discovered for P0 candidates. It does **not** select a runtime, approve a dependency, authorise installation, or close T5. Release artefact checksums identify the published artefact only; they do not replace a platform-specific lockfile or verify the local installed bytes.

#### KaTeX v0.19.4 candidate

| Evidence item | Observed source evidence | Disposition |
|---|---|---|
| Upstream identity | [KaTeX/KaTeX](https://github.com/KaTeX/KaTeX), release [v0.19.4](https://github.com/KaTeX/KaTeX/releases/tag/v0.19.4), published 2026-12-27 | Exact release identified |
| Source tag | Tag points to commit `001dd91dfb970613a91b66b8081a2fa195d418dd` | Source identity recorded; no build executed |
| Package metadata | `package.json` at tag v0.19.4 declares name `katex`, version `0.19.4`, licence MIT and dependency `commander ^15.0.0` | MIT source declaration verified |
| Licence file | `LICENSE` at tag v0.19.4 (Git blob `37c6433e3bedca7a97e08fe35d98582a5f7bac0c`) | MIT notice verified for project source; does not settle bundled-font asset licences |
| GitHub release archive | `katex.tar.gz`, 1,320,598 bytes, SHA-256 `4a3bd3e0e761f6f1a3232473451f0c9b6b5a93bc23d811d37528835b805e59f7` | Release artefact digest recorded |
| Alternate archive | `katex.zip`, 1,348,436 bytes, SHA-256 `8652f6b158aa685ac075e0012d1a78033cf664c780e25e3c6eca353f9c7f16b1` | Release artefact digest recorded |
| Direct package dependency | KaTeX v0.19.4 `pnpm-lock.yaml` resolves `commander@15.0.0` with integrity `sha512-z67u4ZhzCL/Tydu1lJARtEZYWbWaN7oYLHbsuzocr6y4N6WZAagG3RQ4FW61V1/0+jImpj293XfrcYnd1qxtPg==` | Exact lockfile resolution and integrity observed |
| Commander upstream | [tj/commander.js v15.0.0](https://github.com/tj/commander.js/tree/v15.0.0); package metadata and LICENSE declare MIT; package engine is Node `>=22.12.0` | Dependency licence/engine lead verified; KVR's need for this CLI dependency remains to be decided |
| Bundled fonts | Tag v0.19.4 contains 60 files in `fonts/`, in TTF, WOFF and WOFF2 formats. `dockers/fonts/README.md` describes font generation but does not establish font licences. | **BLOCKED:** individual font-source licences, redistribution and embedding obligations not yet established. Do not assume the KaTeX MIT code licence covers all fonts. |
| npm registry archive integrity | npm package page lists 0.19.4; no npm tarball `dist.integrity` value captured in this audit | **Evidence gap:** do not substitute CDN SRI hashes for npm tarball integrity |

#### Matplotlib v3.11.2 candidate

| Evidence item | Observed source evidence | Disposition |
|---|---|---|
| Upstream identity | [matplotlib/matplotlib](https://github.com/matplotlib/matplotlib), release [v3.11.2](https://github.com/matplotlib/matplotlib/releases/tag/v3.11.2), published 2026-09-11 | Exact release identified |
| Signed source tag | Tag object `9cd90a6c5ed35c3988b1f585a78b2d8ab5565a84` points to commit `d3ca9172e392048ec242b90e8423e88d1a3000b2`; GitHub reports valid verified signature | Tag signature evidence observed |
| PyPI source distribution | [matplotlib 3.11.2 on PyPI](https://pypi.org/project/matplotlib/3.11.2/); `matplotlib-3.11.2.tar.gz`, 32.7 MB; SHA-256 `cec596316640f2b394b8f0daa0ea61a8eae82d017b620b9f202befb972a59ea4` | Exact source-artifact digest recorded |
| PyPI provenance | Trusted Publishing provenance points to `matplotlib/matplotlib-release`, commit `fff09636d5353c08fe78496dfdb7d2195cd976db`, workflow `.github/workflows/wheels.yml`; PyPI verified provenance on 2026-09-11 | Provenance metadata observed; this is not a security audit |
| Exact licence | v3.11.2 `pyproject.toml` references `LICENSE/LICENSE`; that file is the Matplotlib License Agreement. PyPI labels it “Python Software Foundation License”. | Source-stated licence text reviewed; do not call it BSD-compatible by assumption or invent an SPDX identifier |
| Python compatibility | `requires-python >=3.11`; classifiers listed for Python 3.11, 3.12, 3.13 and 3.14 | Python 3.15 compatibility is not established by these classifiers; target runtime not selected |
| Runtime requirements | Exact upstream minimums are listed in the register rows above: contourpy, cycler, fontTools, kiwisolver, NumPy, packaging, Pillow, pyparsing and python-dateutil | Direct constraints verified from v3.11.2 `pyproject.toml`; exact transitive versions/licences are not resolved |
| Source-build requirements | meson-python, pybind11 and setuptools_scm constraints are listed in the register rows above | Build-only dependencies; unnecessary if an approved compatible wheel is selected, but wheel choice depends on target platform/runtime |
| Bundled fonts/metrics | v3.11.2 includes DejaVu/Bitstream Vera + Arev notices, STIX with OFL 1.1, Adobe PDF core font metrics terms, Computer Modern files and LastResortHE | DejaVu, STIX and PDF core notice requirements were inspected; Computer Modern and LastResortHE still require asset-level review |
| Target wheel integrity | No KVR target OS/architecture/interpreter has been established | **BLOCKED:** no wheel chosen, pinned or approved |

#### Repository implementation boundary

The inspected ELMS tree at commit `75fb33a83cc6bcff0fd5f57e1ecf9caadde43187` contains product specifications under `IDEATION/` and the Universal Agentic Engineering Skills Pack. The only files matching application/source implementation extensions in the full tree were the skills validator and two YAML templates under `docs/agent-skills/`. No KVR application source tree, runtime manifest, dependency lockfile, client project, backend project or renderer implementation was found. This missing baseline is tracked separately in [Issue #5 — identify the KVR application repository and target runtime](https://github.com/googulthalli/ELMS/issues/5).

Therefore:
- KVR's actual web/backend/Android runtime and build topology are **UNKNOWN** in this repository.
- The KVR SVG renderer is a specified capability, not an implementation verified here.
- A platform-specific Matplotlib wheel cannot be chosen responsibly from this repo alone.
- The release evidence above is a source candidate record, not permission to install, integrate or publish these packages.

#### P0 boundary clarification

The minimal P0 fixture path is KaTeX + Matplotlib + a KVR-controlled SVG primitive implementation. Graphviz is not a mandatory P0 dependency for the current Polity fixture; POL-001 uses KVR SVG primitives. NetworkX is not the layout engine. Geography P0 uses synthetic local GeoJSON without map tiles. Any optional Graphviz, GIS, scientific-computation or advanced subject adapter remains a separately evidenced/approved extension.


## 4. Mandatory role boundaries

- **Biopython** parses/processes supported biological records. It is not a general anatomy/cell illustration renderer.
- **DNA Features Viewer** renders annotated sequence feature maps; do not stretch it into general cell/anatomy diagrams.
- **ETE** renders phylogenetic/hierarchical trees and is conditional on GPL review.
- **Graphviz** supplies graph layout/rendering. **NetworkX** supplies graph data structures and algorithms; do not call it the layout engine.
- **SymPy** and **SciPy** supply trusted mathematical/scientific computation under restricted validated inputs. They are not answer-correctness authorities.
- **GeoPandas, Shapely, pyproj, Rasterio and GDAL** handle data, geometry, coordinate systems and raster processing. They do not grant rights to source datasets or tile services.
- **Plotly static export** is a dependency chain (Plotly, Kaleido, browser runtime and related assets), not a single isolated licence line.

## 5. Map and data policy

1. Treat code licences, dataset licences, database rights and hosted tile-service terms as separate decisions.
2. Do not use the OpenStreetMap public tile server for bulk downloads, tile scraping or prebuilt offline tile archives. Do not assume that the ODbL data licence grants unrestricted tile-service use.
3. For P0 Geography fixtures, use small bundled synthetic GeoJSON or a specifically verified/licensed dataset. No live tiles or network calls.
4. Record dataset URL/source, exact release or retrieval date, geographic coverage, licence, attribution text, modifications, coordinate reference system and checksum.
5. Validate geometry, coordinate assumptions, projection and boundaries independently; licence clearance does not establish geographic correctness.
6. Any later tile provider must be separately reviewed for attribution, caching, rate limits, offline use, commercial use, API keys, availability and cost.

## 6. Required evidence per row

Before a candidate can be considered for adoption, attach:

- Official upstream repository/project and exact release/tag.
- Package registry record and integrity/hash where applicable.
- Licence file at that exact release, plus package-level metadata where it agrees.
- Third-party notices, fonts, sample files, models, datasets and native/transitive dependency inventory.
- Distribution model under review: internal tooling, server-side only, bundled worker, web asset, Android binary or learner-downloadable asset.
- Security/maintenance status, supported runtimes and known native/network requirements.
- Cost and resource implications, including hosting/worker footprint and operational maintenance.
- Owner decision for obligations or ambiguity; legal review where the distribution analysis requires it.

A source URL alone is not sufficient evidence that an exact release has been audited.

## 7. Phase and release gates

- **P0:** only the approved minimal baseline (KaTeX, Matplotlib and KVR SVG primitive path) after exact T5 entries are evidenced and approved. Offline fixtures must pass before any P1 adoption.
- **P1:** selective specialist libraries only where a demonstrated syllabus/learning need justifies added dependency, size, maintenance and licence cost.
- **P2:** animation/interactive 3D only after P1 evidence and a separate product/technical decision.
- No package installation, upgrade, import, execution, asset generation, renderer invocation, network tile access, CI modification or cloud provisioning is authorised by this register.
- Rendering remains a content import/publication preparation operation. Nothing here authorises question-open-time render work or paid LLM/render APIs in the learner path.

## 8. Open owner decisions

| Decision | Why it is needed | Required record |
|---|---|---|
| ETE/GPL-3.0 | Distribution/linking implications are model-dependent | Explicit owner/legal decision with chosen distribution scenario |
| VPython / CC BY claim | Exact software vs asset/documentation scope is unclear | Upstream evidence and explicit attribution/distribution decision |
| Graphviz/EPL + native packaging | Need exact release, binary and packaging obligations | Release evidence and owner decision |
| GEOS / GDAL / PROJ / VTK | Native/transitive components have their own licences and packaging implications | Exact versions, build configuration, notices and decision |
| CairoSVG/LGPL | Linking and distribution model affect obligations | Exact release and distribution-specific review |
| Plotly/Kaleido/Chromium | Export dependency chain and browser binary lifecycle | Component-wise provenance, licence, security and operations decision |
| Fonts / KaTeX assets | Bundling differs between web, Android and server-side render paths | Per-file font/asset licence and embedding evidence |
| Natural Earth / GeoJSON / OSM data | Dataset terms differ from code and tile-service terms | Source, release, licence, attribution and use case |
| Actual P0 dependency set | Current contracts are candidate inventories, not installed/verified lockfiles | Owner/technical decision after evidence review |
| Canonical application repository and target runtime | Current ELMS tree has no KVR app source or app manifest, preventing platform-specific dependency/wheel and renderer verification | Resolve [Issue #5](https://github.com/googulthalli/ELMS/issues/5) with the canonical repo, default branch, actual web/backend/Android stack, lockfiles and CI/build entry points |

## 9. Revision history

| Revision | Date | Summary |
|---|---|---|
| 1.0 | date unverified | Created initial candidate register from the KVR visual-markup and zero-budget rendering contracts. Exact versions and licences remain unverified until release-specific evidence is recorded; no candidate is approved. |
| 1.1 | date unverified | Added upstream P0 release/tag evidence, source artefact hashes, KaTeX/Commander and Matplotlib dependency constraints, Matplotlib licence/font findings, and the missing-application-source boundary. No package was selected, installed or approved. |
| 1.2 | date unverified | Linked the application-repository/runtime blocker (Issue #5) into the repository-boundary evidence and owner-decision register. |
| 1.3 | date unverified | Re-verified the exact KaTeX v0.19.4 source tag/package/changelog; recorded Commander 15 Node/ESM compatibility and the remaining npm tarball-integrity/font-licence gaps; recorded current Node LTS/EOL posture. No dependency approved or installed. |
| 1.4 | date unverified | Added WP-H3 public-registry evidence for Matplotlib/PyPI direct dependencies, PostgreSQL 16/19 lifecycle and Redis licensing distinctions; recorded npm registry/font/Valkey gaps explicitly. No dependency selected, installed or executed. |
| 1.5 | date unverified | Fixed stale header revision; recorded KaTeX 0.19.4 and Commander 15.0.0 npm fields, NumPy 2.5.0/2.4.0 Python-support boundary and Valkey unstable-branch COPYING observation. Exact historical observation times are not recoverable; no dependency selected, installed or executed. |
| 1.6 | 2026-12-27 | Corrected unavailable historical dates to `date unverified`; added builder re-verification provenance for KaTeX 0.19.4 release metadata, Commander 15.0.0 integrity/engine/module fields, NumPy 2.5.0/2.4.0 Python floors and Valkey 9.2.2 BSD 3-Clause COPYING. Exact commands and source limits are recorded in §12. No package was downloaded, installed or executed; no dependency approved. |

## 10. Primary source pointers from the KVR contracts

These are upstream leads referenced by the KVR documents; the exact release/licence evidence must still be verified before adoption.

- [KaTeX versions](https://katex.org/versions) · [KaTeX security](https://katex.org/docs/security)
- [Matplotlib licence](https://matplotlib.org/stable/users/project/license.html)
- [Biopython licence](https://github.com/biopython/biopython/blob/master/LICENSE.rst) · [DNA Features Viewer](https://edinburgh-genome-foundry.github.io/DnaFeaturesViewer/) · [ETE repository](https://github.com/etetoolkit/ete) · [RDKit](https://www.rdkit.org/docs/Overview.html)
- [SciPy](https://scipy.org/) · [SymPy](https://docs.sympy.org/) · [Schemdraw](https://pypi.org/project/schemdraw/) · [Manim Community](https://docs.manim.community/en/stable/) · [PyVista](https://docs.pyvista.org/) · [VPython licence reference](https://www.glowscript.org/docs/VPythonDocs/license.html)
- [GeoPandas](https://geopandas.org/) · [Cartopy](https://cartopy.readthedocs.io/) · [Shapely](https://shapely.readthedocs.io/) · [pyproj](https://pyproj4.github.io/pyproj/) · [Rasterio](https://rasterio.readthedocs.io/) · [GDAL](https://gdal.org/)
- [Folium](https://python-visualization.github.io/folium/latest/) · [Leaflet](https://leafletjs.com/) · [Natural Earth](https://www.naturalearthdata.com/) · [OpenStreetMap copyright](https://www.openstreetmap.org/copyright) · [OSM tile usage policy](https://operations.osmfoundation.org/policies/tiles/)
- [Graphviz licence](https://graphviz.org/license/) · [NetworkX](https://networkx.org/) · [Plotly static export](https://plotly.com/python/static-image-export/) · [CairoSVG](https://cairosvg.org/documentation/) · [Pillow](https://pillow.readthedocs.io/)

---

**T5 completion status: NOT COMPLETE.** This is an initial register artifact, not proof of upstream release verification or owner approvals. The remaining acceptance work is evidence collection and approval recording; no dependencies have been installed or executed.


## 11. Supplemental evidence audit — original observation date unverified

This section extends the earlier P0 snapshot. It does not close T5 or approve a package.

### KaTeX v0.19.4 source identity and toolchain

| Evidence item | Exact observation | Disposition |
|---|---|---|
| Exact upstream package metadata | GitHub source file package.json at tag v0.19.4; blob SHA c96e4d5d6b89311dd8c9891f3a2f9fb545b2134d; name katex, version 0.19.4, package licence MIT, direct dependency commander ^15.0.0 | PASS for package/source identity and source-declared code licence |
| Exact changelog | CHANGELOG.md at tag v0.19.4; blob SHA a21eb8265be5deda307ab3da6d07443d702b00fc; top entry identifies 0.19.4 dated 2026-12-27 and the MathML fix | PASS for release date/change identity |
| Font build documentation | dockers/fonts/README.md at v0.19.4; blob SHA 076bea0c9aaf169f51f3e817e3bbbe04137a5719; documents generated fonts and metrics but does not identify source font licences or grants | BLOCKED: per-font provenance, licence, embedding, subsetting and redistribution still require asset-level evidence |
| Root source licence | LICENSE at v0.19.4; blob SHA 37c6433e3bedca7a97e08fe35d98582a5f7bac0c; MIT licence text | PASS for source-code licence only; not proof that all font assets are MIT |
| Project dependency lock | pnpm-lock.yaml at v0.19.4; blob SHA deff34b1437d20d037f2f8f6ba8acb8def00b674; importer resolves commander 15.0.0 | PASS for source lock resolution; this is not the KVR application lockfile |
| npm registry tarball integrity | npm package page identifies v0.19.4, but registry dist.integrity for the exact katex-0.19.4.tgz was not retrieved in this audit | OPEN: preserve the exact registry integrity gap; do not substitute CDN SRI values or GitHub release archive SHA-256 |
| Runtime compatibility | Commander 15.0.0 is ESM-only and requires Node.js >=22.12.0 per upstream release notes | PASS for minimum runtime constraint; KVR runtime selection remains blocked by issue #5 |

**Important distinction:** exact Git tag/source evidence establishes that the v0.19.4 source exists and identifies its package metadata. A search-engine rendering of the GitHub Releases page showed a stale v0.19.3 “Latest” label; the exact v0.19.4 tag package.json and changelog were read directly and take precedence for source identity. npm registry package metadata also displayed 0.19.4. The registry tarball dist.integrity remains an independent, unresolved evidence item.

### Node runtime posture at the audit date

The official Node.js release table was consulted in the earlier round, but its exact access date is unverified. That historical page described Node 26 as Active LTS; Node 24 and 22 as LTS (Maintenance phase); and Node 20 as EOL (last updated 2026-03-24). Commander 15's >=22.12.0 floor is compatible with the LTS candidates in principle, but actual package-manager, CLI, bundler and deployment compatibility must be checked against the app repository. Node 20 is withdrawn from the proposed baseline. No KVR Node runtime is selected or installed.

### Remaining T5 queue

1. Obtain npm registry dist.integrity for the exact KaTeX 0.19.4 package tarball and reconcile it to the intended installation artefact.
2. Identify and evidence the source licence/provenance for every distributed KaTeX font file; MIT source licensing must not be assumed to cover those assets.
3. Resolve exact releases, registry digests and licence evidence for Matplotlib's nine direct dependencies: contourpy, cycler, fontTools, kiwisolver, NumPy, packaging, Pillow, pyparsing and python-dateutil. A source minimum constraint is not an exact resolution.
4. Identify the canonical KVR application repository/runtime (issue #5) before selecting target wheels, transitive native chains, Node/Android package locks or distribution notices.
5. Review the KVR-controlled SVG renderer implementation once its source repository is identified.

**Disposition:** T5 remains NOT COMPLETE. This addendum improves source/release evidence and corrects the Node constraint; it does not select, approve, install or execute dependencies.


## 12. Supplemental public-registry evidence — WP-H3 (original observation date unverified; correction recorded 2026-12-27)

**Evidence provenance correction — 2026-12-27T23:04:03Z (UTC):** this is the first explicit builder UTC timestamp for the current correction session. The original §12 web/PyPI page fetch times from the earlier round cannot be reconstructed from retained command logs. Accordingly, all historical references to `accessed 2026-12-28` or `auditor-fetched 2026-12-28` are **not accepted as verified observation dates**. They are marked `date unverified` below where they refer to historical observations. The audit record identifies specific facts re-checked on 2026-12-27 UTC, attributed to audit observation `2026-12-27T22:52:35Z` (UTC); do not conflate that observation timestamp with the exact fetch time for each external source.

No package was downloaded, installed, imported or executed. No renderer, build or test was run. This evidence correction does not select or approve dependencies.

### 12.1 KaTeX npm registry — exact-release fields (auditor-supplied primary evidence)

**Evidence provenance:** the independent audit record states that these exact npm registry JSON endpoints were re-fetched and matched on 2026-12-27 UTC (audit observation `2026-12-27T22:52Z`). The precise per-request UTC timestamps are not retained, so the values are attributed to that dated audit rather than assigned invented fetch times. The builder connector in the present session cannot fetch registry.npmjs.org directly.

| Field | Exact endpoint / value | Disposition |
|---|---|---|
| Registry source | [https://registry.npmjs.org/katex/0.19.4](https://registry.npmjs.org/katex/0.19.4) | Exact version endpoint; independently re-verified in audit observation `2026-12-27T22:52:35Z` (UTC); per-request time unrecorded |
| Version / licence | `0.19.4` / MIT | Auditor-supplied registry metadata |
| `dist.integrity` | `sha512-A6BFAST8DIJsneMOcyX59AYfUi7CMul1Mr37YVBLGtXNaSvhY0LBLZPffzlrLtWz2eAtV2DYrR6RkK1rvq2aXw==` | Auditor-supplied; reconcile against any future resolver lock |
| `dist.tarball` | [https://registry.npmjs.org/katex/-/katex-0.19.4.tgz](https://registry.npmjs.org/katex/-/katex-0.19.4.tgz) | Auditor-supplied URL; no tarball downloaded or inspected |
| `dependencies` | `commander ^15.0.0` | Auditor-supplied registry metadata; matches package relationship |
| Bundled fonts | Earlier source-tree audit identified 60 TTF/WOFF/WOFF2 files | **Still BLOCKED:** package-level MIT metadata does not establish per-font provenance/licence, embedding or redistribution obligations |

**Disposition:** exact registry fields are recorded from the auditor observation; this does not approve KaTeX, establish a KVR lock, close font obligations or authorize download/installation.

### 12.2 Commander 15.0.0 — exact npm registry fields (auditor-supplied primary evidence)

**Evidence provenance:** the independent audit record states that this exact npm registry JSON endpoint was re-fetched and matched on 2026-12-27 UTC (audit observation `2026-12-27T22:52Z`). The precise per-request UTC timestamp is not retained; this entry is attributed to that dated audit. The builder connector in the present session cannot fetch registry.npmjs.org directly.

| Field | Exact endpoint / value | Disposition |
|---|---|---|
| Registry source | [https://registry.npmjs.org/commander/15.0.0](https://registry.npmjs.org/commander/15.0.0) | Exact version endpoint; independently re-verified in audit observation `2026-12-27T22:52Z` UTC; per-request time unrecorded |
| Version / licence | `15.0.0` / MIT | Auditor-supplied registry metadata |
| `engines.node` | `>=22.12.0` | Auditor-supplied exact-release field |
| `type` | `module` | Auditor-supplied; ESM package type |
| `dist.integrity` | `sha512-z67u4ZhzCL/Tydu1lJARtEZYWbWaN7oYLHbsuzocr6y4N6WZAagG3RQ4FW61V1/0+jImpj293XfrcYnd1qxtPg==` | Auditor-supplied; byte-identical to the Commander 15.0.0 integrity in KaTeX v0.19.4 `pnpm-lock.yaml` — cross-check PASS |
| KaTeX declared dependency range | `commander ^15.0.0` | Matches KaTeX v0.19.4 dependency metadata recorded in §12.1 |

**Disposition:** exact Commander fields are recorded from the auditor's source observation; the integrity matches the upstream KaTeX source lock. This does not select Commander for KVR, prove the KaTeX CLI is needed, or select Node. Node >=22.12.0 must be assessed against the actual application build after issue #5.

### 12.3 Matplotlib 3.11.2 exact package metadata

| Field | Source | Observation | Disposition |
|---|---|---|---|
| Version and date | https://pypi.org/project/matplotlib/3.11.2/ | Version 3.11.2, released 2026-09-11. | PASS for release identity/date. |
| Licence | Same PyPI page and https://pypi.org/pypi/matplotlib/3.11.2/json | PyPI reports "Python Software Foundation License (License agreement for matplotlib versions 1.3.0 and later)"; classifier repeats that family. | PASS for PyPI-declared metadata; exact licence text remains the Matplotlib License Agreement already recorded in §3.1. |
| Python requirement | Same PyPI page / JSON | `Python >=3.11`; classifiers list 3.11–3.14. | PASS for package metadata; does not decide KVR worker runtime. |
| Provenance | Same PyPI page | PyPI says provenance was verified 2026-09-11 and all 53 release files have provenance metadata. | PASS for presence of PyPI provenance metadata; not a code/security audit. |
| Direct dependency exact resolutions | Matplotlib project metadata/source | Nine direct dependencies remain minimum constraints, not a full resolved lock in this register. | OPEN; no exact compatible version set or target wheel selected. |

### 12.4 Matplotlib direct-dependency PyPI metadata

The following rows intentionally distinguish **current PyPI page metadata** from the exact version resolution used by Matplotlib 3.11.2. The pages do not, by themselves, prove which transitive versions a compatible environment would resolve.

| Direct dependency | Public PyPI page read | Licence metadata observed | Python metadata observed | Evidence disposition |
|---|---|---|---|---|
| contourpy | https://pypi.org/project/contourpy/ | BSD-3-Clause | Current page: Python >=3.12 | Current latest metadata only. Exact Matplotlib-compatible release/digest unresolved. |
| cycler | https://pypi.org/project/cycler/ | BSD License | Current page: Python >=3.8 | Current page metadata read; exact Matplotlib-compatible release/digest unresolved. |
| fontTools | https://pypi.org/project/fonttools/ | MIT | Current page: Python >=3.11 | Current page metadata read; exact Matplotlib-compatible release/digest unresolved. |
| kiwisolver | https://pypi.org/project/kiwisolver/ | BSD License | Current page: Python >=3.10 | Current page metadata read; exact Matplotlib-compatible release/digest unresolved. |
| NumPy | https://pypi.org/project/numpy/ | `BSD-3-Clause AND 0BSD AND MIT AND Zlib AND CC0-1.0` | Current page: Python >=3.12 | Multi-license metadata preserved verbatim; exact Matplotlib-compatible release/digest unresolved. |
| packaging | https://pypi.org/project/packaging/ | NOT VERIFIED in this round | NOT VERIFIED in this round | No metadata assertion made. |
| Pillow | https://pypi.org/project/pillow/ | `MIT-CMU` | Current page: Python >=3.11 | Compound licence expression preserved; exact Matplotlib-compatible release/digest unresolved. |
| pyparsing | https://pypi.org/project/pyparsing/ | MIT | Current page: Python >=3.9 | Current page metadata read; exact Matplotlib-compatible release/digest unresolved. |
| python-dateutil | https://pypi.org/project/python-dateutil/ | `BSD-3-Clause`; project text explains post-2017 dual Apache-2.0/BSD-3-Clause contributions and earlier BSD-only contributions | Current page: Python >=3.11 | Preserve project-level nuance; exact Matplotlib-compatible release/digest unresolved. |

**Additional upstream Python-boundary evidence:** the independent audit record documents a builder re-check of PyPI JSON for NumPy 2.5.0 and 2.4.0 on 2026-12-27 UTC (audit observation `2026-12-27T22:52Z`). The exact per-request timestamp was not retained. PyPI metadata reports NumPy 2.5.0 `requires_python >=3.12` and NumPy 2.4.0 `requires_python >=3.11`. For a Python 3.11 target, the evidenced NumPy ceiling is therefore 2.4.x; this is not a complete Matplotlib-compatible resolution or platform-wheel decision.

**Compatibility warning:** current latest metadata for contourpy and NumPy says Python >=3.12, while Matplotlib 3.11.2 itself declares Python >=3.11. This does not prove that Matplotlib 3.11.2 cannot work on Python 3.11: older direct-dependency releases may satisfy its lower bounds. It does prove that selecting each package's current latest release independently would be unsafe without a resolver and exact release compatibility review. Since the target runtime and lock policy are unknown (issue #5), no compatibility claim is made and no version is pinned here.

**Provenance limitation:** PyPI pages surfaced provenance presence for some current releases (for example Matplotlib, NumPy, Pillow, fontTools, kiwisolver and python-dateutil), but no complete set of exact artifacts, SHA-256 digests, provenance attestations and compatible-version resolutions was captured for all nine dependencies. This table is licence/metadata reconnaissance, not supply-chain acceptance.

### 12.5 PostgreSQL 16 vs 19 — support comparison only

Source: https://www.postgresql.org/support/versioning/ (official PostgreSQL versioning policy; historical access date unverified).

| Major | Current minor shown | Supported | First release | Final release / support end |
|---|---:|---|---|---|
| 19 | 19.0 | Yes | 2026-11-19 | 2031-11-19 |
| 16 | 16.16 | Yes | 2023-09-14 | 2028-11-09 |

The policy states that major versions are supported for five years and that major upgrades require dump/reload or `pg_upgrade`; release notes for intervening majors should be reviewed. This is lifecycle evidence, **not a database selection**. Hosting provider availability, extensions, backup/restore, migration and upgrade tooling, operational familiarity and recovery testing remain to be evaluated after issue #5.

### 12.6 Redis / Valkey licence alternatives — evidence only

Sources:
- https://redis.io/legal/licenses/ (official Redis licensing page; historical access date unverified)
- https://redis.io/compare/open-source/ (official Redis Open Source comparison; historical access date unverified)
- https://valkey.io/ (project source pointer; exact release licence not separately fetched in this round)

| Product/version family | Public licence statement observed | Implication / limitation |
|---|---|---|
| Redis 8+ | RSALv2 OR SSPLv1 OR AGPLv3 | Redis says RSALv2 and SSPLv1 are not OSI open-source licences; AGPLv3 is OSI-approved and copyleft. The selected licence and hosted/service model must be reviewed. |
| Redis 7.2 and earlier | BSD-3-Clause | Different historical licence family; do not apply it to Redis 8+. |
| Redis Community Edition 7.4–7.8 | RSALv2 OR SSPLv1 | Source-available terms; not the BSD licence used by 7.2 and earlier. |
| Valkey | BSD 3-Clause; [COPYING at tag `9.2.2`](https://github.com/valkey-io/valkey/blob/9.2.2/COPYING) and [COPYING on `unstable`](https://github.com/valkey-io/valkey/blob/unstable/COPYING) independently verified from GitHub raw-content API in audit observation `2026-12-27T22:52Z` UTC | **Builder-verified from primary GitHub source** (audit command: `gh api "repos/valkey-io/valkey/contents/COPYING?ref=unstable"` and `?ref=9.2.2`; exact per-request timestamps not retained). Both retrieved files declare BSD 3-Clause. Any later selected Valkey release must be checked at its own tag. |

Redis 8 is not automatically the preferred choice. Valkey remains an alternative candidate, not a decision. No cache/queue service is justified by evidence from the actual KVR application repository yet.

### 12.7 WP-H3 disposition

| Track | Status |
|---|---|
| KaTeX npm `dist.integrity` / `dist.tarball` | BLOCKED — registry endpoint inaccessible |
| KaTeX individual bundled-font licence inventory | BLOCKED — no exact font-level licence evidence captured |
| Commander exact registry metadata for 15.0.0 | NOT VERIFIED — current npm page is not exact-version registry metadata |
| Matplotlib 3.11.2 PyPI release/licence/Python/provenance metadata | PASS for displayed fields |
| Nine Matplotlib direct dependency licences/metadata | PARTIAL — eight observed at current PyPI pages, packaging not verified; none resolved/pinned to a Matplotlib-compatible release set |
| PostgreSQL 16/19 support lifecycle | PASS for versioning table comparison; no database choice |
| Redis 8 licences and historical version distinctions | PASS for official Redis statements; no distribution selection |
| Valkey exact release/licence | PASS for inspected tag `9.2.2` (BSD 3-Clause); any subsequently selected tag must be rechecked |

**T5 remains NOT COMPLETE.** No package has been approved or installed, no lockfile has been generated, and no renderer or test has been executed. Issue #5 remains a hard blocker for platform-specific resolution and for a final dependency recommendation.

