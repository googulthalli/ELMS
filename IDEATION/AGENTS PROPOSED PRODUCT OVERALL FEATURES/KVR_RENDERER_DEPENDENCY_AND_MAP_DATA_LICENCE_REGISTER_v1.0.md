# KVR Renderer, Dependency and Map-Data Licence Register

**Document:** Renderer, dependency, font, dataset and map-service register  
**Version:** 1.0 (initial evidence-led inventory)  
**Date:** 28 December 2026  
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
| KaTeX | TBD / not selected | MIT (verify exact package + bundled assets) | TeX renderer | P0 | Local/batch import or publish | Exact package integrity, CSS/fonts, notices, supported assets, web/Android bundling | No; evidence needed |
| KaTeX bundled fonts/assets | Per exact KaTeX release; TBD | Asset-specific; inspect every font/file | Font/render asset | P0 | Bundled static client/render assets | Font licence, embedding, modification and redistribution terms; notices | No; evidence needed |
| Matplotlib | TBD / not selected | BSD-compatible (verify release and wheels) | Static chart/plot renderer | P0 | Local/batch | Python/runtime support, wheels, transitive packages, bundled fonts and output asset policy | No; evidence needed |
| KVR-controlled SVG primitive renderer | Internal implementation; version TBD | Repository-owned code; confirm contributor and third-party asset provenance | Renderer | P0 | Local/batch | Establish implementation dependencies; SVG sanitisation, resource limits, no raw author-supplied paths/scripts | No; owner/technical confirmation |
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

## 9. Revision history

| Revision | Date | Summary |
|---|---|---|
| 1.0 | 2026-12-28 | Created initial candidate register from the KVR visual-markup and zero-budget rendering contracts. Exact versions and licences remain unverified until release-specific evidence is recorded; no candidate is approved. |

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
