# KVR Studies — Zero-Budget Rendering and Hosting Strategy

**Document:** Low-cost rendering architecture, open-source library shortlist and OCI Always Free assessment  
**Version:** 1.0  
**Revision:** 1.1 — subject-wise renderer and data-library coverage for Biology, Physics, Geography, History and Polity  
**Research date:** 28 December 2026  
**Status:** Proposed architecture guidance; no cloud account, service, dependency or production topology is selected or provisioned  
**Scope:** Educational content authoring and render pipeline for one KVR Studies website, one Android app and their shared backend

---

## Revision history

| 1.2 | 2026-12-28 | Linked the T5 licence register and clarified it is not a lockfile or approval to install or execute dependencies. |
| Revision | Date | Summary |
|---|---|---|
| 1.0 | 2026-12-28 | Established the staged open-source rendering strategy, offline/batch workflow and OCI Always Free assessment. |
| 1.1 | 2026-12-28 | Expanded the ecosystem by subject and documented renderer/data-library roles, licence considerations and map-data constraints. |
| 1.2 | 2026-12-28 | Added the initial T5 renderer/dependency/map-data licence register link; candidate versions and licences are explicitly unapproved pending exact-release evidence. |

## Related dependency and map-data licence register

The candidate packages, fonts, native/transitive dependencies, datasets and hosted map services in this strategy are tracked in the [KVR Renderer, Dependency and Map-Data Licence Register](./KVR_RENDERER_DEPENDENCY_AND_MAP_DATA_LICENCE_REGISTER_v1.0.md). That register is an evidence and approval record, not a dependency lockfile or permission to install or execute candidates. Exact release/version, upstream licence, asset/data terms and distribution obligations must be verified before adoption. No candidate is approved merely because it appears in this strategy.

## 1. Executive recommendation

For the initial near-zero-budget stage:

1. Keep external LLMs as replaceable file-based content authors; do not make a paid LLM API a runtime dependency.
2. Accept a versioned, app-independent KVR Educational Markup format and typed visual specifications in XLSX/CSV imports.
3. Generate expensive figures once during import/review or publication preparation, not every time a learner opens a question.
4. Start with open-source, local, CPU-based renderers and static SVG/PNG output.
5. Use one small, bounded Python rendering worker for the first chart/graph/diagram adapters, subject to the repository's actual stack and deployment evidence.
6. Consider OCI Always Free as a useful development/pilot compute option, not a guaranteed zero-cost, high-availability production promise.
7. Keep content sources, generated assets and backups portable so the system can move to another host without changing the authoring format.

The lowest-cost architecture is often **local or batch generation + static cached assets + a simple learner rendering client**. There is no need to run a Python plotting engine every time a test question is displayed.

## 2. Proposed content pipeline

~~~text
External LLM / Human Author
       |
       v
Versioned XLSX / CSV + KVR Markup + typed visual payloads
       |
       v
Operator Upload
       |
       v
Immutable Source Artifact + Hash
       |
       v
Isolated Parse / Sanitise / Schema Validation
       |
       v
Math Parser + Visual Schema Validators
       |
       v
Editorial Preview: source + rendered visual + diagnostics
       |
       v
Authorised Human Correction / Re-verification
       |
       v
Trusted Render Worker (approved adapters only)
       |
       v
Versioned SVG / PNG / MathML / Structured Content Assets
       |
       v
Question Draft / Review / Approval / Publication
       |
       v
Website and Android render the same content version
~~~

The external LLM does not connect to the website, app, APIs, database or renderer worker. It returns an authoring file. The operator is the only MVP 0 bridge into the KVR import workflow.

## 3. Candidate open-source rendering/tool ecosystem

These are candidate libraries, not a requirement to install all of them. Pin versions, check transitive licences and run small corpus-based tests before adoption.

| Subject / need | Candidate project | Actual responsibility | Licence / operational note | Suggested stage |
|---|---|---|---|---|
| TeX mathematics | KaTeX | TeX to HTML+MathML equation rendering | MIT; pin exact tested package/assets | P0 |
| General 2D plots/charts for every subject | Matplotlib | Static charts, time series, vectors, histograms, axes, annotations and SVG/PNG/PDF export | Matplotlib project uses a BSD-compatible licence; verify transitive wheels | P0 |
| Basic educational figures | KVR-controlled SVG primitive renderer | Shapes, arrows, labels, callouts, simple cells, geometry, number lines, timelines and flowcharts from typed payloads | First-party code; no new third-party library required | P0 |
| Symbolic mathematics | SymPy | Trusted exact arithmetic, algebra/calculus transformation and expression/plot preparation | BSD; data parser must be restricted; not a correctness oracle | P1 |
| Scientific numerical calculations | SciPy | Approved numerical solvers, integration, interpolation and scientific computation behind fixed schemas | BSD; do not accept executable LLM code | P1 |
| Biology — sequence/data handling | Biopython | Parse/process supported biological sequence and structure records; optional supporting data layer | Biopython License Agreement; inspect file-level notices because some files are dual licensed | P1 / selective |
| Biology — DNA feature maps | DNA Features Viewer | Linear/circular annotated DNA/GFF/GenBank feature maps; exports PNG/JPEG/SVG/PDF through Matplotlib | MIT; specialist DNA visual, not anatomy/cell illustration | P1 |
| Biology — phylogenetic trees | ETE Toolkit | Build, annotate and render phylogenetic/hierarchical trees | GPL-3.0; legal review before shipping/bundling in a proprietary product | P1, conditional |
| Biology/Chemistry — molecular diagrams | RDKit | Chemical structure depiction and selected molecular operations | BSD; molecular chemistry only, not general biological illustration | P1 |
| Biology/Physics — 3D scientific models | PyVista / VTK | Meshes, surfaces, 3D geometry and volume/scientific visualisation | PyVista MIT; VTK and native binary/runtime footprint must be checked | P1, optional worker |
| Physics — circuit diagrams | Schemdraw | Electrical/electronic circuits, logic and timing figures | Project states MIT; inspect optional extras and output | P1 |
| Physics/Math — educational animations | Manim Community | Programmatically generated explanatory animations and PNG/MP4/WebM/GIF output | MIT; high render cost and video/LaTeX/FFmpeg-related runtime dependencies; batch only | P1/P2 |
| Physics — interactive 3D | VPython / Web VPython | Browser-based interactive 3D models and simulations | Published project licence is CC BY 4.0; attribution and client runtime need review | P2 / selective |
| Geography — vector GIS | GeoPandas | Load, filter, join, analyse and plot geospatial vector data | BSD-3-Clause; depends on other geospatial libraries | P1; selective P0 static maps |
| Geography — map projections and plotting | Cartopy | Geographic projections and transformation/plotting on Matplotlib | BSD-3-Clause; data source and CRS still need validation | P1; selective P0 static maps |
| Geography — geometry operations | Shapely + GEOS | Validate and transform planar geometric objects and boundaries | Shapely BSD-3-Clause; GEOS dependency separately LGPL-2.1 | P1 |
| Geography — coordinate transforms | pyproj / PROJ | Convert coordinate reference systems and projections | Review pyproj and PROJ licences/version compatibility separately | P1 |
| Geography — raster maps | Rasterio / GDAL | Read, write, inspect and process geospatial raster datasets | Rasterio licence and GDAL/native dependency obligations require exact version review | P1 |
| Geography — interactive map shell | Folium / Leaflet | Produce interactive browser maps with markers, vector overlays and popups | Folium MIT; tile service and geographic data have separate terms | P1; network-dependent |
| History — timeline/chronology | Matplotlib + KVR timeline schema | Dated/approximate chronology, comparative timelines and annotated periods | No dedicated History renderer needed; source precision and uncertainty are essential | P0 |
| History — event/lineage diagrams | Graphviz + NetworkX + KVR tree schema | Cause/effect networks, succession/dynasty trees and relationships | NetworkX BSD-3-Clause; Graphviz EPL-2.0; review packaging | P0 simple / P1 complex |
| Polity — institutions/processes | Graphviz + NetworkX + KVR flow/tree schema | Constitutional hierarchy, government process, legislative workflow and institutional relations | Shared diagram grammars; accurate legal source and effective date required | P0 simple / P1 complex |
| Polity — data/election maps | Matplotlib, GeoPandas, Cartopy, Plotly | Sourced representation charts, geographic/constituency visuals and data summaries | Boundary/election datasets and map service terms are separate from code licences | P1 |
| Interactive statistical charts | Plotly | Browser-based interactive charts, maps, 3D and statistics | Plotly.py MIT; static export currently introduces Kaleido + Chrome/Chromium | P1; use only if learning task needs interaction |
| Vector/raster conversion | CairoSVG / Pillow | SVG-to-PNG/PDF conversion and raster asset processing | CairoSVG LGPL-3.0; Pillow licence/dependency must be audited | P1 / output adapter |

**Important category distinction:** Biopython, SymPy, SciPy, GeoPandas, Shapely and NetworkX are primarily data/computation/analysis tools; they do not each supply a ready-made finished educational illustration. Pair them with a suitable renderer such as Matplotlib, Graphviz, ETE, DNA Features Viewer, RDKit, PyVista or the KVR-controlled SVG renderer.

### Subject-wise application notes

**Biology**
- P0 can cover cell/organelle/life-cycle/anatomy/classification illustrations using a small KVR primitive schema and Matplotlib, without installing a large bioinformatics stack.
- DNA Features Viewer is appropriate for annotated gene/sequence tracks. Biopython can parse/process records that feed that renderer.
- ETE is suitable for phylogenetic/hierarchical trees but carries GPL-3.0; treat it as conditional until legal review.
- RDKit handles molecular chemistry depictions. PyVista can support optional 3D biological models when a reliable licensed source mesh exists.
- A library's ability to process a structure does not guarantee it contains authoritative anatomy data or a legally reusable model.

**Physics**
- Start with Matplotlib for graphs, vector diagrams, motion plots and field/measurement charts; use KVR SVG primitives for ray diagrams, force arrows and labelled apparatus.
- SciPy/SymPy may support trusted, restricted numerical/symbolic calculations where a renderer needs calculated data. Do not execute LLM-authored Python or treat an approximate simulation as physical proof.
- Schemdraw is suited to circuit and timing diagrams.
- Manim is useful for high-quality mathematical/physics animations, but render the video offline/in a batch worker; do not make it a live learner-request dependency.
- PyVista/VPython are optional for 3D; test actual browser/Android delivery and device performance first.

**Geography**
- Use GeoPandas, Shapely, Cartopy, pyproj and Rasterio together where necessary for sourced map layers, coordinate systems, projections, vector boundaries and raster imagery.
- Start with static map figures from permitted local vector data. Interactive Folium/Leaflet is optional, not a prerequisite for question rendering.
- Never assume that "open map data" means every tile server can be used without limits. The OpenStreetMap public tile service requires visible attribution and caching and prohibits bulk tile downloads/offline prefetched archives. Use a provider whose terms fit the exact use case or self-host/prepare licensed offline data.
- Record data source, publication/collection date, licence, CRS, projection, extent and current-versus-historical boundary status.

**History**
- Use the shared timeline, map, lineage-tree and event-network schemas; Matplotlib, Graphviz/NetworkX and GeoPandas/Cartopy are sufficient building blocks.
- Do not force approximate or disputed dates into exact timeline positions. Record source and date precision.
- Historical maps require period-appropriate boundaries and data; a modern political map is not a proxy for ancient or medieval borders.

**Polity**
- Use the shared hierarchy, process-flow, tree, graph, table and chart schemas. Graphviz/NetworkX are useful for complex relationships; Matplotlib/Plotly for representation and data charts; GIS renderers for verified electoral/constituency maps.
- Record jurisdiction and effective/as-of date for constitutional, statutory, institutional and election claims. Renderer output cannot validate current law or constitutional meaning.


### 3.1 Why this shortlist?

- The subject matrix distinguishes data processing from final rendering, instead of treating every Python package as a diagram generator.
- GeoPandas provides geospatial operations and Cartopy supplies projections/transformation and Matplotlib plotting; their spatial datasets, projections and CRS must still be validated.
- DNA Features Viewer specifically renders sequence feature maps and works with Biopython records; ETE specifically renders phylogenetic/hierarchical trees.
- PyVista provides 3D scientific meshes/visualisation but has a larger native/VTK footprint than simple SVG/Matplotlib figures.
- Manim supports batch animation output but uses materially more CPU and media tooling than static illustrations.
- The public OpenStreetMap tile server has a separate tile usage policy: visible attribution, caching and no bulk download/offline tile prefetch. Code library licence does not grant unrestricted map tile use.
- Graphviz EPL-2.0, ETE GPL-3.0 and CairoSVG LGPL-3.0 need a distribution-specific review. A private server-side render worker, a bundled app dependency and an asset distributed to learners are not identical licence scenarios.
- Each exact package version, native dependency, data file, font and generated model asset must be recorded in the software/data bill of materials before production adoption.

Official references and licence sources are collected in Section 9.

## 4. What should run where?

### 4.1 Authoring time

External LLMs generate source files. The operator can choose whichever LLM/provider is affordable or available at that time. Do not add an in-app token/API charge simply to create questions.

### 4.2 Import and review time

Run parsing, safety validation and preview generation once per import/revision. Render only the changed visual payloads. Keep the job resumable and idempotent, and preserve source files unchanged.

### 4.3 Publication preparation

Generate final immutable or content-addressed visual assets using the renderer versions approved for publication. Store source payload, output asset, hashes, alt text, dimensions, renderer version and audit reference. A renderer upgrade should regenerate only the affected derived output after fixture validation.

### 4.4 Learner runtime

The learner clients should display:
- Validated canonical text/markup through native web/app render adapters.
- Equation rendering using the approved math renderer.
- Generated static chart/diagram assets from the immutable question version.
- Optional interactive visuals only where explicitly approved and available.

Do not run arbitrary Python, network graph algorithms, expensive symbolic calculations or external LLM calls while a learner opens a question. Static output makes the runtime lighter, less variable and cheaper.

## 5. Python rendering worker — safe use

Python libraries are useful, but the worker must be a **trusted renderer**, not a Python execution service for LLM authors.

Permitted input:
- Versioned JSON payloads matching an enabled KVR visual schema.
- Validated scalar data, labels, graph nodes/edges and supported math expressions.
- Approved asset references already processed by the upload/media pipeline.

Never permit:
- Author-supplied Python source execution or dynamic imports.
- Shell execution, arbitrary subprocesses, package installation at render time or arbitrary file paths.
- Open network access or remote URL fetches from imported visual content.
- Unbounded expression sampling, graph size, recursion, macro expansion, output dimensions or rendering time.

Use a restricted worker identity and temporary storage; impose CPU, memory, wall-clock, input-size, expression, object-count and output-size ceilings. Keep secrets and production credentials out of the worker. Make render jobs idempotent and cache by source hash + renderer version + configuration/font version.

A content author's code sample may be displayed as inert educational text only where a code question requires it. It must never be executed by the import/render system.

## 6. Oracle Cloud Infrastructure Always Free — current assessment

Oracle's official documentation currently describes a set of Always Free resources that remain free for the life of the account when used within the specified eligibility limits and home region. The main compute allowance includes:

- Up to 1,500 OCPU-hours and 9,000 GB-hours per month for Ampere A1 compute, equivalent in the documented Always Free example to 2 OCPUs and 12 GB memory when used continuously for the month.
- Up to two VM.Standard.E2.1.Micro AMD instances, each with 1/8 OCPU and 1 GB RAM.
- 200 GB total Always Free block volume capacity.
- 20 GB Always Free object storage after a trial has ended and the tenancy is in Always Free-only status; the official page describes a different tier split while the account is in trial/paid status.
- 10 TB per month of outbound data transfer.
- Up to two Always Free Autonomous AI Database instances, each with 20 GB storage in the cited current documentation, subject to session and service restrictions.

These are Oracle-published quotas, not a promise that a particular shape will be available in the selected region at the moment of provisioning. Always Free compute must be in the tenancy's home region. Oracle documents temporary out-of-host-capacity errors for Always Free shapes.

### 6.1 Important constraints and risks

- **Free trial is not recurring free capacity.** Oracle currently advertises US$300 credits for up to 30 days; the Always Free resources are a separate offer.
- **Idle compute reclamation:** Oracle may reclaim an idle Always Free VM. Its documented idle test looks at a seven-day period and thresholds for CPU, network and (for A1) memory utilisation.
- **Autonomous Database restrictions:** the Always Free database has a limited resource profile. Oracle's current documentation states 20 GB per database and 30 concurrent database sessions. Its HTTP access through APEX/ORDS/Database Actions is separately rate-limited; Oracle describes approximately 3–6 simultaneous HTTP users for that access path. Do not confuse those HTTP limits with a guarantee for a normal application backend.
- **Object storage is small:** 20 GB is useful for a pilot's generated assets and limited uploads, but not a substitute for a deliberate retention/archive/backup strategy.
- **Budgets are alerts, not hard spending caps:** Oracle documents budgets as soft limits and says alert evaluation occurs periodically, typically every 24 hours. A budget does not automatically stop resource creation or spending.
- **Always Free is not a service-level or high-availability guarantee.** Provisioning capacity, account state, region availability, reclamation and service restrictions matter.
- **Home region is consequential:** Always Free compute and some database resources are tied to the tenancy's home region. Choose it only after comparing latency, service availability and support for the required Always Free resources.

### 6.2 Recommended use for KVR

Use OCI Always Free as a **candidate low-cost development and early pilot host** for a small API/backend, a lightweight Python render worker and modest object storage, only after measuring the actual application and checking region capacity.

Do not make it the only copy of exam questions, learner records, payment evidence or generated assets. Keep portable database backups and content/asset exports in a separate location that is not dependent on the same VM/account.

Do not move the primary database to Autonomous Database simply because it is free. First check the existing repository's database choice, connection model, migration cost, concurrency, backups, export portability and operations skills. Avoid building against APEX/ORDS as the main learner API without testing the documented HTTP-user restriction.

### 6.3 Cost guardrails before enabling paid billing

1. Provision only resources explicitly marked Always Free eligible in the chosen home region.
2. Avoid GPU instances, paid compute shapes, paid managed services, paid load balancers, paid block/object storage overages and non-free networking features unless the owner approves the cost.
3. Create a compartment/tag for KVR resources and set very low budget alert thresholds. Remember that budget alerts are soft, delayed alerts, not spend prevention.
4. Configure compartment quotas/service limits where supported and review estimated cost before provisioning each resource.
5. Review Cost Analysis and usage regularly; remove unused paid resources, unattached volumes and snapshots.
6. Keep an independent backup/export and rehearse restore. Do not treat a free-tier VM or trial credit as a backup.
7. Do not enter a card/upgrade or accept a paid plan unless the owner understands the billing behavior and explicitly authorises it.

## 7. Suggested rollout for a nearly-zero-budget start

### Stage 0 — no new cloud bill

- Finalise the KVR Markup and visual payload contract.
- Generate and validate sample content locally using existing development equipment.
- Use local/offline Python rendering for the first charts and static diagrams.
- Store source payloads and generated assets with hashes and test fixtures in the existing project workflow.
- Do not add paid LLM APIs, image-generation APIs or hosted diagram services as runtime dependencies.

### Stage 1 — minimum-host pilot

- Evaluate OCI Always Free A1 only if an account can provision it in the intended home region.
- Deploy the smallest coherent backend and one bounded rendering worker, based on the repository's actual stack.
- Generate diagrams on import/publication; serve cached assets to learners.
- Load-test database connections, concurrent attempts, uploads, question rendering and backups with synthetic data.
- Verify no non-free resources or usage overages have been created.

### Stage 2 — cost-informed scale

Measure monthly active users, peak concurrent attempts, database sessions, CPU/memory, generated assets, object storage, egress, backup size, failed render rate and render queue time. Scale only where evidence requires it. Keep the app and content format provider/cloud portable.

### 7.1 What an Always Free VM is not suitable for

Do not plan to run a production LLM, GPU model inference, arbitrary student-generated code execution, heavy 3D/animation pipelines or peak-time bulk rendering on this small allowance. Those are separate capacity and security problems.

## 8. Architecture decisions still open

The repository's actual web/backend/database/mobile implementation must be inspected before selecting:
- The exact OCI compute shape and operating system.
- Database host/service and backup design.
- Queue/job implementation for render tasks.
- Whether Python runs in the main backend environment or a small isolated worker.
- How the web and Android clients display SVG, MathML and raster fallbacks.
- Exact dependency pins and licences.
- Production monitoring, restore and billing guardrails.

This document does not authorise cloud provisioning, billing upgrade, a database migration or a production deployment.

## 9. Official sources consulted

### Oracle

- [OCI Free Tier overview](https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier.htm) — free trial and Always Free distinction; home region.
- [Always Free resources](https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm) — compute, storage, object storage, data transfer, notifications and other quotas.
- [Always Free Autonomous AI Database](https://docs.oracle.com/en-us/iaas/autonomous-database-serverless/doc/autonomous-always-free.html) — storage/session/HTTP access restrictions.
- [Oracle OCI Budgets](https://docs.oracle.com/en-us/iaas/Content/Billing/Concepts/budgetsoverview.htm) — soft limits and alert evaluation.

### Open-source rendering and subject-specific tools

- [Matplotlib](https://matplotlib.org/) · [Matplotlib license](https://matplotlib.org/stable/users/project/license.html)
- [SymPy plotting](https://docs.sympy.org/latest/modules/plotting.html) · [SciPy](https://scipy.org/faq/)
- [Biopython](https://biopython.org/) · [Biopython licence text](https://github.com/biopython/biopython/blob/master/LICENSE.rst)
- [DNA Features Viewer documentation](https://edinburgh-genome-foundry.github.io/DnaFeaturesViewer/) · [DNA Features Viewer licence](https://github.com/Edinburgh-Genome-Foundry/DnaFeaturesViewer/blob/master/pypi-readme.rst)
- [ETE Toolkit](https://etetoolkit.org/) · [ETE repository and GPL-3.0 declaration](https://github.com/etetoolkit/ete)
- [RDKit overview](https://www.rdkit.org/docs/Overview.html) · [RDKit molecule drawing](https://www.rdkit.org/docs/source/rdkit.Chem.Draw.html)
- [PyVista](https://docs.pyvista.org/) · [Manim Community](https://docs.manim.community/en/stable/) · [VPython](https://vpython.org/) · [VPython CC BY 4.0 licence](https://www.glowscript.org/docs/VPythonDocs/license.html)
- [Schemdraw on PyPI](https://pypi.org/project/schemdraw/)
- [GeoPandas](https://docs.geopandas.org/en/stable/about.html) · [GeoPandas ecosystem](https://geopandas.org/en/stable/community/ecosystem.html)
- [Cartopy](https://cartopy.readthedocs.io/stable/) · [Shapely](https://shapely.readthedocs.io/en/stable/) · [Folium documentation](https://python-visualization.github.io/folium/latest/) · [Folium MIT licence](https://github.com/python-visualization/folium/blob/main/LICENSE.txt)
- [OpenStreetMap tile usage policy](https://operations.osmfoundation.org/policies/tiles/) · [OpenStreetMap copyright and attribution](https://www.openstreetmap.org/copyright)
- [NetworkX documentation and BSD-3-Clause licence](https://networkx.org/documentation/)
- [Graphviz licence](https://graphviz.org/license/)
- [CairoSVG documentation and LGPL-3.0 licence](https://cairosvg.org/documentation/)
- [Plotly static image export](https://plotly.com/python/static-image-export/)
- [KaTeX security](https://katex.org/docs/security) · [MathJax accessibility](https://docs.mathjax.org/en/latest/basic/accessibility.html)

---

**Verification limitation:** This is a research/specification document only. No OCI service was provisioned, no cloud budget or quota was configured, no Python package was installed, and no render worker, cost benchmark, load test or production backup was executed.
