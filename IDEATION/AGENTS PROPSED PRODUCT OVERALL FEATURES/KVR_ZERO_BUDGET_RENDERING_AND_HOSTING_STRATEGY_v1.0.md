# KVR Studies — Zero-Budget Rendering and Hosting Strategy

**Document:** Low-cost rendering architecture, open-source library shortlist and OCI Always Free assessment  
**Version:** 1.0  
**Research date:** 28 December 2026  
**Status:** Proposed architecture guidance; no cloud account, service, dependency or production topology is selected or provisioned  
**Scope:** Educational content authoring and render pipeline for one KVR Studies website, one Android app and their shared backend

---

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

| Learning/visual need | Candidate tool | Recommended responsibility | Stage |
|---|---|---|---|
| Formula typesetting | KaTeX | TeX source to HTML+MathML visual/semantic formula | P0 |
| Complex math accessibility alternative | MathJax 4 | Prototype if the real TeX corpus or assistive-technology tests expose KaTeX limitations | Evaluation only |
| Scientific charts and plots | Matplotlib | Static line/bar/scatter/histogram/plot output to SVG/PNG/PDF | P0 |
| Symbolic mathematics | SymPy | Trusted symbolic algebra/calculus/exact arithmetic and plot preparation using a restricted expression grammar | P1, selective P0 utility only after security tests |
| Graph theory and structured networks | NetworkX | Represent/analyse graph relationships and compute layouts; not the final renderer by itself | P1 |
| Graph/tree layout and rendering | Graphviz | Render approved graphs/trees with a dedicated adapter; review EPL 2.0 distribution obligations | P1 |
| Basic geometry and non-verbal reasoning | KVR-controlled SVG primitive renderer | Number lines, shapes, coordinate figures, pattern grids, Venn diagrams, geometry and transformations from validated data | P0 |
| Circuit and logic figures | Schemdraw | Specialist electrical/electronic circuit and timing/state diagram renderer | P1 when syllabus requires |
| Chemistry molecule depiction | RDKit | Validated molecular structures and 2D/selected 3D chemistry visuals | P1 when syllabus requires |
| Interactive plots | Plotly | Browser interaction when a learning task truly needs zoom/pan/exploration | P1; static export has extra runtime requirements |

### 3.1 Why this shortlist?

- Matplotlib is a mature scientific plotting system with static and interactive outputs; its licensing documentation describes a BSD-compatible licence basis.
- SymPy's plotting module covers 2D and 3D, parametric and implicit plots and uses Matplotlib as its current plotting backend.
- NetworkX's own documentation says its core purpose is graph analysis, not advanced graph visualisation, and recommends dedicated visualisation tools such as Graphviz.
- Graphviz is currently licensed under Eclipse Public License 2.0; review how it is packaged and distributed before embedding it.
- Schemdraw is a Python package for circuit schematics, timing diagrams, state machines and flowcharts; its PyPI page currently reports an MIT licence.
- RDKit is a BSD-licensed cheminformatics toolkit with Python wrappers and molecule drawing output in PNG or SVG.
- Plotly static export requires Kaleido and a Chrome/Chromium runtime in the current official instructions. That additional dependency is why it is not the first static chart renderer.

Official references are collected in Section 9.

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

### Open-source rendering

- [Matplotlib](https://matplotlib.org/) · [Matplotlib license](https://matplotlib.org/stable/users/project/license.html)
- [SymPy plotting](https://docs.sympy.org/latest/modules/plotting.html)
- [NetworkX drawing](https://networkx.org/documentation/stable/reference/drawing.html)
- [Graphviz license](https://graphviz.org/license/)
- [Schemdraw on PyPI](https://pypi.org/project/schemdraw/)
- [RDKit overview](https://www.rdkit.org/docs/Overview.html) · [RDKit molecule drawing](https://www.rdkit.org/docs/source/rdkit.Chem.Draw.html)
- [Plotly static image export](https://plotly.com/python/static-image-export/)
- [KaTeX security](https://katex.org/docs/security) · [MathJax accessibility](https://docs.mathjax.org/en/latest/basic/accessibility.html)

---

**Verification limitation:** This is a research/specification document only. No OCI service was provisioned, no cloud budget or quota was configured, no Python package was installed, and no render worker, cost benchmark, load test or production backup was executed.
