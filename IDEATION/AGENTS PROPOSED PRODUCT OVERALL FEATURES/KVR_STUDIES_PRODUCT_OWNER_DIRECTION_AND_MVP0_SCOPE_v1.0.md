# KVR Studies — Product Owner Direction and MVP 0 First-Revenue Scope

**Document:** Product-owner direction and immediate release boundary  
**Version:** 1.0  
**Date captured:** 27 December 2026  
**Revision:** 1.4 — subject-wise visual coverage and staged specialist Python renderers added  
**Last revised:** date unverified  
**Status:** Owner direction captured; proposed MVP 0 baseline pending explicit scope freeze  
**Customer-facing brand:** KVR Studies  
**Repository / engineering codename:** ELMS (retain until the owner separately approves a repository rename)  
**Authority:** Owner's direction recorded in the 27 December 2026 discussion, read alongside the existing MVP 01 scope and competitor research  
**Companion research:** [Product Overall Features Research and Final Proposal](./PRODUCT_OVERALL_FEATURES_RESEARCH_AND_FINAL_PROPOSAL_v1.0.md) · [Competitor Feature Matrix and Source Register](./COMPETITOR_FEATURE_MATRIX_AND_SOURCE_REGISTER_v1.0.md)

---

## Revision history

| Revision | Date | Summary |
|---|---|---|
| 1.0 | 2026-12-27 | Captured the owner-directed single-academy model and initial first-revenue MVP 0 boundary. |
| 1.1 | date unverified | Added controlled question import, validation, sanitisation and manual correction/editor requirements. |
| 1.2 | date unverified | Added external-LLM mathematical authoring and equation-rendering requirements. |
| 1.3 | date unverified | Added semantic KVR visual markup, typed diagrams and the near-zero-budget rendering workflow. |
| 1.4 | date unverified | Added subject-wise visual coverage and staged specialist Python renderers. |

## 1. Executive decision

Build **one KVR Studies exam-preparation business delivered through one website application and one Android application**. The owner operates the business and sells learning products directly to competitive-exam aspirants in Andhra Pradesh and Telangana.

This is **not** a multi-academy SaaS product, white-label LMS, or software platform for sale to other coaching centres. The immediate commercial goal is to launch a small, reliable product set, earn the first revenue, learn from real learner behaviour, and reinvest revenue into the next capabilities.

### Product shape

| Surface | MVP 0 responsibility |
|---|---|
| **KVR Studies website application** | Public website and SEO pages, exam/product catalogue, learner portal, primary checkout, learner account, test-taking, results, study material and owner/admin workspace. |
| **KVR Studies Android application** | Learner-facing companion app for sign-in, purchased-product access, practice/mock tests, results and revision. It uses the same backend and entitlements as the website. |
| **Shared backend and database** | One source of truth for identity, exam catalogue, questions, tests, products, orders, payment status, entitlements, attempts and results. |
| **Owner/admin workspace** | Web-based. No separate Android admin application is required for MVP 0. |

The website and Android app are two clients of one KVR Studies product, not two independently operated products. Do not duplicate business rules, payment records, scoring or entitlement logic between them.

## 2. Product-owner direction versus planning assumptions

### 2.1 Direction supplied by the owner

1. The public brand is **KVR Studies**.
2. The business is operated by the owner for the owner's learners.
3. The primary region is Andhra Pradesh and Telangana.
4. The intended audience includes TET, DSC, APPSC, Police Constable, Police SI and other competitive-exam aspirants.
5. The first commercial milestone is **MVP 0**.
6. The owner intends to earn from MVP 0 and reinvest in later development.
7. Both a website application and an Android application are desired.

### 2.2 Recommendations made in this proposal

- Treat the website as the primary discovery, marketing and checkout channel.
- Treat Android as a shared-backend learner client; initially evaluate a consumption-only model for Google Play distribution.
- Launch with the first exam/product packages for which content is ready and demand is strongest. The product catalogue should be extensible across the named exam families, but MVP 0 must not promise complete content coverage for every exam on day one.
- Start with one-time purchases and free/sample products. Defer recurring subscriptions until repeat value and renewal behaviour are demonstrated.
- Keep owner operations simple enough for one person to run. Add narrowly scoped staff permissions only when a real helper/operator needs them.
- Keep the existing research and competitor comparison as a reference library, not as a checklist requiring every competitor feature.

### 2.3 Decisions not silently assumed

The owner has not yet ranked the first exam streams, confirmed the first paid packages, selected a payment gateway, or selected the Android implementation framework. These remain explicit decisions. They do not prevent defining the product direction, but they must be settled before the corresponding implementation contracts are frozen.

## 3. Positioning and target market

### Product category

**Regional competitive-exam preparation and practice commerce.** KVR Studies helps aspirants prepare through organised question practice, exam-like mock tests, test series, current-affairs assessments and study materials.

The long-term catalogue may cover:

- Teacher eligibility and recruitment: AP TET, TG TET, AP DSC and Telangana DSC.
- Public-service recruitment: APPSC and relevant Telangana public-service examinations.
- Police recruitment: Police Constable and Sub-Inspector examinations in AP and Telangana.
- Other relevant state and central competitive examinations as content demand and production capacity permit.

The product should have one exam taxonomy and one application. An exam is a catalogue/content configuration, not a separate website or app.

**Important scope distinction:** Supporting an exam category in the data model does not mean that a complete, high-quality package for every exam must exist at MVP 0 launch. Initial content breadth must follow verified learner demand and the owner's capacity to create, review and maintain accurate questions.

## 4. Operating model and architecture boundary

### 4.1 Single-academy ownership

- One KVR Studies brand, one operator/owner organisation and one public catalogue.
- No customer-created academies, tenant provisioning, tenant billing, tenant-level domains, white-label configuration or per-academy app builds in MVP 0.
- Do not implement an enterprise multi-tenant permissions system merely to preserve a hypothetical SaaS future.
- Keep authorization and data ownership clear. Add staff roles only when there is an actual operational need.
- Reconsider multi-academy SaaS only after a separate business case, owner decision and architecture review.

### 4.2 Shared application services

The website and Android app must use the same authoritative services for:

- Authentication and learner profile.
- Exam, subject and topic catalogue.
- Question bank and approved question versions.
- Test, test-series, set and exam-template definitions.
- Product catalogue, orders, payment verification and entitlements.
- Test attempts, saved answers, scoring and result history.
- Bookmarks and revision items.
- Support requests and essential notifications.

The client may present the experience differently by device, but must not calculate commercial access or final scores as an independent authority.

### 4.3 Architecture choices deliberately left open

Do not select a new framework, database, hosting provider, payment provider or mobile framework from this product brief alone. Inspect the current ELMS repository and its existing stack first. Prefer the smallest maintainable architecture that can serve the website and Android client through stable interfaces. Do not introduce microservices, multi-tenant abstractions, event-streaming infrastructure or a large configuration platform without a measured need.

## 5. MVP 0 — first-revenue product scope

MVP 0 is the smallest coherent release that lets a learner discover a KVR Studies product, register, obtain access, practise, see a trustworthy result and return; and lets the owner create products, publish them, receive payment and understand sales.

### 5.1 Public website and learner web application — P0

- KVR Studies home page with clear exam categories and a direct route to available products.
- Public exam landing pages and product detail pages with exam, subjects/topics, included tests/material, language, price, validity, access conditions and support contact.
- Search and simple filters by exam, subject and product type.
- Mobile-first responsive design, usable on low-to-mid-range Android devices and slower connections.
- Learner registration, sign-in, password/account recovery and profile.
- Learner dashboard: purchased products, available tests, remaining validity where applicable, recent attempts and revision entry points.
- Order history and clear payment/access status.
- Terms, privacy notice, refund/contact information and help/support pages.
- Search-engine-readable public product pages; do not make all acquisition depend on paid advertising.

### 5.2 Android learner application — P0

The Android app should provide the same learner identity and learning access as the website:

- Sign-in and account recovery.
- Learner home and entitled-product list.
- Test-series navigation and test launch.
- Reliable test player, answer saving, submission and results.
- Explanations and revision items permitted by the learner's entitlement.
- Access to purchased digital study material where technically and legally appropriate.
- Essential account, privacy and support controls.
- Basic push notifications only where they solve a real learner need and the learner has the required choice/permission.

The Android app must not become a second content-management system. Content creation, imports, pricing and operational reporting stay in the web admin workspace.

**Android payment policy gate:** Google Play's current guidance generally requires Play Billing when a Play-distributed app sells access to digital content or functionality inside the app. It also recognises consumption-only apps through which users sign in and access content purchased elsewhere; such an app cannot sell those digital products inside the app. India has an alternative-billing programme, but use of it requires programme enrolment and additional user-experience, trust/safety, reporting and fee requirements. Therefore:

1. **MVP 0 option to evaluate first:** website checkout; Android is consumption-only and reads the same server-side entitlement after the learner signs in. Do not add an in-app external-checkout link or purchase prompt unless a policy review confirms the exact flow is permitted.
2. **Later option:** add Google Play Billing, or evaluate India's eligible alternative-billing programme, only after comparing fees, integration effort, settlement/reconciliation and user experience.
3. Re-check the live Play policy and programme terms immediately before Play submission. This document is product planning, not legal or platform-policy approval.

Official references (accessed 27 December 2026):
- [Google Play Payments policy](https://support.google.com/googleplay/android-developer/answer/9858738?hl=en-IN)
- [Understanding Google Play's Payments policy — including consumption-only apps](https://support.google.com/googleplay/android-developer/answer/10281818?hl=en)
- [India alternative-billing requirements](https://support.google.com/googleplay/android-developer/answer/13306652?hl=en)

### 5.3 Question bank and content operations — P0

- One central question bank reusable across tests and test series.
- Minimum metadata: exam, subject, topic, language, difficulty, question type, source/reference and status.
- Question statement, answer options, correct answer, explanation, marks and negative marks where relevant. Mathematical content uses the shared TeX-based equation contract; rich content uses semantic KVR markup and enabled typed visual schemas.
- Start with the question types required by the first launch products; single-correct MCQ is the default starting point unless the selected exam requires another type.
- P0 Excel/CSV import using a published, versioned canonical template that external LLMs can populate without direct website/app/API/database access. Include field mapping for recognised header aliases; require explicit mapping for ambiguous or unknown columns. Use \(...\) for inline equations and \[...\] for display equations in text cells; dollar delimiters are not canonical.
- Safe upload intake: verify file signature, extension, size, workbook structure and row count; reject malformed/encrypted/unsupported files and macro-enabled workbooks. Never execute workbook macros, formulas, external links or embedded scripts. Parse in an isolated worker with resource/time limits.
- Preserve the original uploaded file unchanged as a private, immutable import artefact with a content hash, actor, timestamp, template version and parser version. Create a separate typed working copy for sanitisation, validation and correction.
- Automatic safe sanitisation before preview: normalise line endings and safe outer whitespace; use Unicode NFC only where verified; preserve Telugu combining marks, ZWJ/ZWNJ, mathematics, LaTeX and meaningful spacing; allow-list supported rich-text formatting; remove executable markup, event-handler attributes and unsafe URL schemes; validate media using actual file type, dimensions and size. Never auto-correct semantic question content, answer keys, option order, marks, negative marks, language or exam rules.
- Import-time schema and type-specific validation at row and field level: required question/option fields, question type, correct answer mapping, marks, negative marks, difficulty, subject/topic tags, language, groups/references, media and duplicates. Show blocking Errors, reviewable Warnings and informational notices with row/field location and correction guidance. Never silently delete or merge duplicates.
- A professional correction workspace with a spreadsheet-style batch view and a full manual question editor. Allow authorised staff to edit the stem/instruction, choices, correct answer(s), explanation, question type, marks, negative marks, tags, difficulty, language, answer-time hint, KVR semantic markup, typed visual payloads and media/alt text; add a missing question; exclude a row from the current batch; and apply safe bulk metadata edits. Preview the learner-facing question, including Telugu/English, coloured semantic callouts, formulas, charts and enabled diagrams. Preserve original markup, TeX and visual specifications; parser success does not prove educational or mathematical correctness.
- Re-verify all changed rows and cross-row relationships after edits. Errors block commit. Warnings require explicit authorised review/acceptance with a reason. Show imported, valid, corrected, excluded, duplicate, warning and blocked counts.
- Commit only selected validated rows as Draft/Needs Review through an auditable, idempotent operation; publishing to the reusable question pool or a live test is a separate authorised action. Generate a downloadable row/field error and correction report. Failed jobs can resume without duplicate records.
- Manual creation/editing uses the same canonical question editor and validation rules as imported questions. A later correction to a published/used question creates a new version; it never rewrites completed attempts or historical answer keys.
- Version published questions and answer keys so a later correction does not silently change an already completed learner attempt.
- Manual test assembly and preview before publication.
- Telugu and English content may be offered where it is actually prepared. The learner explicitly chooses the preferred language; do not silently switch language based on location or device.

**External LLM hand-off, mathematics and visual authoring — P0:** external LLMs deliver versioned XLSX/CSV files only; they have no KVR login, app integration, API credential or direct database write. Use TeX source with **\(...\)** for inline and **\[...\]** for display equations. In addition, allow only the published semantic KVR Educational Markup vocabulary for rich text and visual roles (key concept, definition, formula, worked example, exam tip, common mistake, warning, memory aid and similar). KVR's design system maps these semantic roles to accessible colours and layouts; authors do not set CSS or app components. Support a selected, validated set of static chart, coordinate-plot, number-line, geometry, Venn, tree/flowchart and non-verbal reasoning pattern specifications where needed by the first launch exam products. The canonical visual schema must be subject-extensible for Biology (cell/anatomy/life-cycle diagrams), Physics (vectors, motion/ray diagrams and graphs), Geography (sourced static maps and spatial displays), History (timelines, dated historical maps and lineage/event diagrams) and Polity (institutional hierarchies, legislative/election flows and sourced data visuals). Enable only those nodes required by the chosen saleable exam packages; specialist renderers remain optional and staged. Create the visual assets through trusted local renderers at import/review/publication preparation, cache them and serve the same immutable content/asset version to web and Android. Do not execute external-LLM HTML, CSS, JavaScript or Python. A parse pass is not educational/mathematical validation; authorised human review remains mandatory. Normative references: [KVR Math Equation Content Contract](./KVR_MATH_EQUATION_CONTENT_CONTRACT_v1.0.md), [KVR Educational Content and Visual Markup Contract](./KVR_EDUCATIONAL_CONTENT_AND_VISUAL_MARKUP_CONTRACT_v1.0.md), and [External LLM Authoring Prompt Module](./KVR_EXTERNAL_LLM_AUTHORING_PROMPT_MODULE_v1.0.md).

**Near-zero-budget rendering and hosting — proposed:** prefer offline/local or batch generation with open-source libraries, static cached assets and no paid LLM/render API at learner runtime. Matplotlib plus the restricted KVR SVG primitive renderer are the initial general-purpose foundation. Keep subject libraries in optional, separately pinned renderer groups: Biology — Biopython/DNA Features Viewer/ETE/RDKit/PyVista; Physics — SciPy/SymPy/Schemdraw/Manim/PyVista/VPython; Geography — GeoPandas/Cartopy/Shapely/pyproj/Rasterio/Folium; History — timeline, historical-map, event and lineage schemas using Matplotlib/GeoPandas/Cartopy/Graphviz/NetworkX; Polity — constitutional/process graphs and sourced charts/maps using Graphviz/NetworkX/Matplotlib/Plotly/GeoPandas. Do not install every library for MVP 0. Biopython and GeoPandas are data-processing tools rather than universal illustrators; ETE and Graphviz have licence review needs; geographic tiles/data have separate rights and service limits. OCI Always Free may be evaluated for a small development/pilot host, subject to resource availability, idle reclamation, free-tier limits and billing safeguards; it is not assumed to be a guaranteed production SLA or a hard-cost cap. No cloud provider or database migration is selected. See [KVR Zero-Budget Rendering and Hosting Strategy](./KVR_ZERO_BUDGET_RENDERING_AND_HOSTING_STRATEGY_v1.0.md).

**Outside MVP 0:** DOCX/Word bulk import is a later P1 capability and must use the same safe staging, validation, sanitisation and correction workflow as Excel/CSV. PDF/OCR extraction, automatic AI question generation, automatic translation, autonomous publishing and elaborate multi-stage content workflows remain later capabilities. AI-assisted extraction, if introduced, must create drafts for human review.

### 5.4 Test and test-series delivery — P0

- Standalone practice quiz/mock test.
- Test Series → Set → Test structure where the product needs it.
- A test can be free or paid through the product's entitlement rules.
- Exam-specific duration, instructions, question ordering, marks, negative marks and allowed attempts.
- Timed test mode with server-authoritative end time.
- Save answers reliably, recover from refresh/app interruption and resume within the configured attempt policy.
- Idempotent final submission: a retry must not create a second scored attempt or duplicate result.
- Store the exact question, answer-key, marks and exam-rule versions used for an attempt.
- Result with total score, correct/wrong/unanswered counts, accuracy, time spent and explanations where access is permitted.
- Question navigation appropriate to the selected exam template.
- Use an NTA-style CBT template only for exams where that interaction model is appropriate. Do not force all TET, DSC, APPSC and Police tests into one universal NTA interface.
- Bookmark a question for later revision; keep a persistent bookmark distinct from an attempt-only “mark for review” state.

**Defer:** adaptive testing, AI-generated personalised plans, public all-India ranks, high-stakes proctoring and complex multi-stage exam simulations unless a specific first launch product requires them.

### 5.5 Products, payments and entitlements — P0

Start with a small catalogue that can be sold and supported reliably:

- Free sample test or sample set.
- Paid standalone mock test.
- Paid test series.
- Paid digital PDF/eBook or current-affairs study pack when ready.
- **Paid subject-wise packages, each independently listed and purchasable** (for example, a package for one subject with its own included tests/materials, price, validity, access conditions and support description). A learner must be able to buy only the subject they need; these packages must not be available exclusively through a combined bundle.
- An optional **flat multi-subject Mega Bundle** may combine selected subject-wise packages into one separately purchasable discounted offer. It is an additional choice, not a replacement for standalone subject packages. Keep the MVP 0 implementation one level deep: no nested bundles, bundle-of-bundles, complex coupon stacking or dynamic price optimiser.

Commercial rules:
- One-time payments first, with clear price, validity, included content and refund terms.
- One simple coupon mechanism only if required for the first campaign; no stacking or complex rule engine.
- Free enrolment must work without a payment transaction.
- Verify payment success on the server using the gateway's verified transaction/webhook, not the client redirect alone.
- Create the learner entitlement once per valid paid order; handle repeated webhook delivery safely.
- Use one entitlement check for website and Android access.
- Record payment pending, success, failure, refund and entitlement state separately.
- Provide the owner with a way to reconcile orders and payment status.

**Defer:** recurring subscriptions/autopay, nested mega-bundles, affiliate commissions, multi-level campaign engines, print-book ordering, inventory and logistics. These add operational and financial complexity before the first revenue model is proven.

### 5.6 Owner/admin workspace — P0

A single web-based owner workspace is sufficient at launch:

- Create and edit exam categories, subjects and topics.
- Import, review and publish questions.
- Create tests, sets and test series; preview before publishing.
- Create product pages, price, validity and included content.
- View learners, orders, payment state, entitlements and attempt history.
- Correct or unpublish faulty content without rewriting historical attempts.
- Handle basic refunds/access corrections with an audit record.
- View essential business and test reports.
- Export essential learner/order/attempt data in a controlled format.
- Manage essential support enquiries.

Use the owner role first. Add a small number of least-privilege staff roles when there is a real person and responsibility to assign. Do not build four independent enterprise dashboards, SAML/SCIM, affiliate portals or granular group-level administration for a single-operator MVP.

### 5.7 Learner retention, support and reporting — P0

- Learner dashboard and order/attempt history.
- Bookmarks and a simple wrong-question/retry list.
- Essential transactional notifications: account, payment, access, test schedule/result and service notices.
- Direct email and manual WhatsApp Business support are sufficient initially; support must be reachable and visible.
- A simple support enquiry record or contact workflow; no full helpdesk product is required.
- Owner reports: sales by product and date, successful/failed payments, registrations, free-to-paid movement, product activation, test starts/completions, average scores and question-quality signals.
- Use a few actionable metrics, not a large analytics dashboard.

### 5.8 Security, privacy, accessibility and operations — P0

- Server-side authorization for every protected product, test, result, file, order and admin action.
- Secure session and credential handling; rate-limit authentication and sensitive endpoints.
- Payment details remain with the selected payment provider where possible; store verified transaction references, not card credentials.
- Validate upload size/type and never publish an unreviewed import batch.
- Keep a minimal audit record for price changes, publication, refunds, entitlement overrides and role changes.
- Publish clear privacy, terms, refund and support information; minimise personal data collection.
- Provide a documented process to handle learner data access, correction, deletion and retention requests, subject to applicable legal retention requirements.
- Review obligations under applicable Indian data-protection law and rules with qualified counsel before launch, including any child-user scenario. Do not treat a single checkbox as a complete privacy programme.
- Back up the database and uploaded content; rehearse at least one restore before launch.
- Monitor application errors and payment-webhook failures.
- Test mobile usability, keyboard access, readable contrast, form labels, screen scaling and actual Telugu/English font rendering on target devices.

## 6. What is deliberately not in MVP 0

| Defer until evidence justifies investment | Reason |
|---|---|
| Multi-academy SaaS, tenant administration and white-labeling | KVR Studies is the operator and seller; no academy customer model has been chosen. |
| iOS application | Android is the requested mobile platform; avoid an additional platform before demand exists. |
| Enterprise SAML SSO, SCIM and institution directory sync | Not needed for direct-to-aspirant sales. |
| Subscription/autopay system | Prove product value and repeat purchase before recurring billing. |
| Nested Mega Bundles and advanced coupon stacking | A small one-time catalogue is easier to sell and reconcile. |
| Affiliate network and commission payouts | Add only when direct sales and margins are understood. |
| Print fulfilment, warehouse and delivery tracking | Physical operations distract from digital test products. |
| AI tutor, AI question generation, adaptive tests and AI study plans | Higher content, safety and quality risk; first build trustworthy questions and results. |
| Video-course LMS, live classes, community, certificates and SCORM/LTI | Not required for the exam-practice and digital-material business model. |
| Advanced leaderboards, national rankings and cohort percentiles | Need reliable population scale, privacy controls and careful interpretation. |
| Sophisticated DRM and claims of preventing all copying | Use proportionate access controls first; no DRM can promise zero capture. |
| Automated WhatsApp campaigns and complex notification journeys | Manual support and essential transactional notifications are enough to start. |
| Full custom helpdesk and enterprise BI | Basic enquiry handling and a few owner metrics are enough to validate demand. |

This is a deliberate reduction of scope, not a rejection of these future ideas.

## 7. MVP 0 domain vocabulary and invariants

Use one shared business model for web and Android. Candidate concepts:

- **Exam / ExamFamily:** AP TET, TG TET, DSC, APPSC, Police Constable, Police SI and future catalogued exams.
- **Subject / Topic:** the syllabus structure used to classify content.
- **Question / QuestionVersion:** reusable authored item and immutable published version.
- **Test / TestSet / TestSeries:** assessment and its optional grouping.
- **ExamTemplate:** rules for time, navigation, scoring, sectioning and allowed attempts.
- **Product:** purchasable/free item such as a mock test, test series or PDF pack.
- **Order / PaymentTransaction:** commercial intent and verified payment lifecycle.
- **Entitlement:** server-side grant that determines what the learner may access.
- **Attempt / Answer / Result:** learner's attempt, saved response and reproducible score.
- **Bookmark / RevisionItem:** learner's persistent revision references.
- **SupportEnquiry / AuditEvent:** essential operations and accountability.
- **ImportJob / ImportRow / ImportIssue:** staged question-import batch, source row and validation/correction issue.
- **ImportSourceArtifact / SanitisationEvent / ImportCommit:** immutable original file, recorded safe transformations and final commit reference.
- **QuestionRevision / QuestionApproval:** versioned manual or imported question changes and the editorial approval state.

Core invariants:

1. The website and Android app resolve access from the same server-side entitlement.
2. Client-side state or a payment success screen cannot grant paid access.
3. One verified order/payment must not grant duplicate entitlements when webhooks retry.
4. The final score is calculated by the server using the rules and content versions attached to the attempt.
5. Editing a live question must not silently rewrite a completed attempt or its historic result.
6. Bookmarking is not the same as marking a question for review during one attempt.
7. Exam-specific behaviour belongs to an explicit template/configuration; do not encode one examination's rules as universal.
8. The MVP has one KVR Studies operating scope; no tenant provisioning or tenant-isolation layer is required unless the owner later changes the business model.
9. An import never overwrites its original source file; the parsed/sanitised/editorial working copy is separate and every transformation/correction is traceable.
10. Import retries and commits are idempotent; a retry cannot create duplicate questions or silently overwrite existing questions.
11. No imported row with a blocking validation error can be committed; warnings require explicit authorised acceptance and an audit reason.
12. Question-level AnswerTimeSeconds is an optional guidance value only. TestDurationSeconds belongs to the test/exam-template configuration and alone controls the authoritative exam timer; it is never inferred by summing question hints.
13. External LLMs are untrusted file authors; they cannot bypass operator-authorised staging, markup/visual/math validation, human review, draft commit or separate publication.
14. TeX source, KVR markup and typed visual specifications are preserved with immutable question versions; rendered output is derived data.
15. No arbitrary imported HTML/CSS/JavaScript/Python is executed or injected into learner clients.
16. Only allow-listed visual payloads can reach a bounded, trusted renderer. Generated assets retain source, hash and renderer-version identity; learner views use cached assets.
17. Visuals and colours must have semantic meaning, accessible text alternatives and a usable non-colour-only signal.

## 8. MVP 0 release acceptance gate

MVP 0 is not ready merely because pages render or a test can be opened. The following end-to-end journey must work:

1. A learner discovers a public KVR Studies product page on the website and understands what is included, its language, price and validity.
2. The learner registers and can sign in on the website and Android app with the same account.
3. The learner takes a free sample test without payment.
4. The learner pays for a digital product through the approved website checkout flow; the backend verifies the transaction and grants access exactly once.
5. The same entitlement is recognised on both clients.
6. The learner starts a test, answers questions, is able to recover after a connection interruption and submits once.
7. The server returns the expected score from the exact published question/answer-key and marking-rule versions.
8. The learner can review permitted explanations and use bookmarks/revision.
9. The owner can trace the order, payment, entitlement and attempt, correct content safely and see basic sales/usage reports.
10. A representative Excel/CSV import can be uploaded, mapped, safely sanitised, validated, corrected manually, re-verified and committed to Draft/Needs Review without altering the original source or creating duplicates. Invalid answers, malformed data and ambiguous time values are blocked with actionable diagnostics.
11. An externally generated XLSX/CSV file containing inline/display TeX, KVR semantic markup and an enabled visual specification is imported without external LLM access to KVR services. Malformed/unsafe content is blocked with row/field diagnostics; valid content renders in web and Android previews; source markup/TeX/specification is preserved; a human independently checks the mathematics, chart data, diagrams and answer keys; mobile, colour-contrast, MathML, screen-reader and TalkBack checks are recorded.
12. A visual-render worker accepts only approved typed payloads, has explicit CPU/memory/time/output limits, performs no arbitrary code execution or remote fetching, and reuses cached render output for learner views. A source or renderer version change invalidates the corresponding cache.
13. For every subject and specialist visual enabled in the launch catalogue, representative fixtures pass factual/data, source/licence, rendering, accessibility and web/Android checks. Unsupported subject nodes are reported instead of silently omitted.
14. Backup restore, security checks, privacy/support information and the Android distribution/payment-policy review have evidence before public release.

A failed payment, lost answer, duplicate attempt, incorrect score, unauthorised content access or untraceable refund is a release blocker.

## 9. Delivery sequence

| Slice | Outcome | Exit evidence |
|---|---|---|
| **0 — Offer and content readiness** | Select first saleable exam products, prepare approved questions/explanations, define price/validity and draft product pages. | A real product can be described and sold; content has an owner and review process. |
| **1 — Shared foundation** | Identity, exam taxonomy, question/version model, product and entitlement contracts, basic admin permissions. | Contracts and key invariants are testable; no tenant/SaaS scope has slipped in. |
| **2 — Web revenue journey** | Public site, learner web app, import/admin, test delivery, website checkout and owner reports. | Full web purchase-to-test journey passes. |
| **3 — Android learner client** | Android sign-in, entitlement-aware catalogue and core test/result/revision experience using the shared backend. | Same test and entitlement scenarios pass on real Android devices; billing model and Play policy are cleared. |
| **4 — Controlled pilot and launch** | Invite a limited initial learner group, handle support, measure conversion and fix correctness/usability defects. | Owner reviews real sales, completion, support burden, payment reconciliation and product feedback before expanding. |

Build and verify shared backend contracts before duplicating client-facing functionality. The Android client can be developed alongside the web app once the required APIs and behaviour are stable.

## 10. Business metrics for reinvestment decisions

Measure a small funnel and operational health from the first pilot:

- Public product-page visits → registrations → free-test starts → free-test completions → paid orders.
- Successful payment rate, failed/pending payment count, refunds and payment-to-entitlement delay.
- First paid-product activation, test starts, test completions and repeat attempts.
- Gross sales and net receipts after gateway charges, refunds and applicable taxes.
- Revenue by exam family and product.
- Support enquiries per paying learner and owner time spent on manual operations.
- Content defects, answer-key corrections and test-session failures.

Do not invent success thresholds before a baseline exists. Set targets after the first real cohort. Reinvest in features that improve acquisition, purchase conversion, learner completion, repeat purchase, reliability or reduce the owner's operating burden.

## 11. Open owner decisions before scope freeze

1. Which one to three exam streams have the strongest ready-to-sell content and demand for the first launch?
2. Which actual paid products, prices and validity periods will be in the first catalogue?
3. Which languages and question types are present in those first products?
4. Which website payment gateway and authentication method give acceptable fees, reliability and support?
5. Will Android launch as consumption-only first, or will the owner fund and operate an in-app billing route after reviewing the applicable Play programme?
6. Which Android framework/distribution method fits the existing repository and available implementation capability?

These are bounded launch decisions, not a reason to turn MVP 0 into a broad discovery or SaaS project.

## 12. Key risks and controls

| Risk | MVP 0 control |
|---|---|
| Too many exam streams delay launch | Prioritise only content-ready saleable packages; keep catalogue extensible. |
| Poor question quality damages trust | Human review, import preview, versioned answer keys and correction workflow. |
| Lost answers or incorrect scores | Server-authoritative attempt state, autosave/resume, idempotent submission and reproducible scoring. |
| Duplicate or incorrect payment grants | Verified webhooks, idempotency and order/entitlement reconciliation. |
| Android billing-policy violation | Consumption-only option or compliant billing programme; review current policy before submission. |
| One-person operations become overloaded | Simple admin workflows, bulk Excel/CSV import and limited support/analytics. |
| Privacy/security incident | Data minimisation, access controls, secure uploads, backups, audit records and legal review. |
| Premature platform complexity consumes budget | No multi-tenancy, microservices, AI automation, enterprise SSO or advanced marketing engine in MVP 0. |

## 13. Relationship to earlier documents

- [MVP 01 Full Scope Definition v3.0](../MVP%2001%20Full%20Scope%20Definition.md) remains preserved as the earlier broad requirements baseline. It is **not** a requirement to ship every listed P0 item in MVP 0. The MVP 0 exclusions and reductions in this document govern immediate planning where the documents differ.
- [Product Overall Features Research and Final Proposal v1.0](./PRODUCT_OVERALL_FEATURES_RESEARCH_AND_FINAL_PROPOSAL_v1.0.md) remains the broad feature and strategic research inventory. This document resolves its business-model question as one owner-operated KVR Studies academy and defines the smaller MVP 0 release boundary.
- [Competitor Feature Matrix and Source Register v1.0](./COMPETITOR_FEATURE_MATRIX_AND_SOURCE_REGISTER_v1.0.md) remains a reference for market expectations, not a mandate to copy competitors.
- [KVR Math Equation Content Contract v1.0](./KVR_MATH_EQUATION_CONTENT_CONTRACT_v1.0.md) is the normative TeX hand-off and rendering contract.
- [KVR Educational Content and Visual Markup Contract v1.0](./KVR_EDUCATIONAL_CONTENT_AND_VISUAL_MARKUP_CONTRACT_v1.0.md) defines semantic formatting, accessible theme roles, visual payloads and approved renderers.
- [KVR External LLM Educational Authoring Prompt Module v1.0](./KVR_EXTERNAL_LLM_AUTHORING_PROMPT_MODULE_v1.0.md) is the reusable copy-ready module for the owner's master LLM prompt.
- [KVR Zero-Budget Rendering and Hosting Strategy v1.0](./KVR_ZERO_BUDGET_RENDERING_AND_HOSTING_STRATEGY_v1.0.md) records the subject-wise open-source renderer and data-library shortlist, licence/map-tile caveats and current OCI Always Free assessment.
- No document in this change authorises a production deployment, irreversible platform choice, paid vendor commitment, or merge to the protected/default branch.

## 14. Repository skills used

The following repository skills were read and applied to this product-direction and documentation change:

| Skill | Application in this work |
|---|---|
| `.agents/skills/agentic-engineering-orchestrator` | Selected the new-product workflow and the smallest relevant skill set. |
| `.agents/skills/repository-discovery` | Rechecked repository, branch, authority documents, skills and current PR before editing. |
| `.agents/skills/product-discovery` | Separated owner direction, learner market, commercial outcome, assumptions, constraints and non-goals. |
| `.agents/skills/research-source-verification` | Verified official subject-library capabilities, release/licence information and geographic map/tile usage rules. |
| `.agents/skills/specification-contracts` | Defined external LLM file hand-off, TeX, semantic markup, typed visual payloads, rendering boundaries and observable release criteria. |
| `.agents/skills/domain-modeling` | Defined shared exam/question vocabulary plus source TeX/markup, visual specifications/assets and derived render-cache ownership. |
| `.agents/skills/architecture-decisions` | Compared one shared backend with separate client logic; kept framework/vendor choices open pending repository evidence. |
| `.agents/skills/task-planning` | Sequenced offer readiness, shared foundation, web revenue journey, Android client and pilot. |
| `.agents/skills/accessibility-localization` | Included semantic colour roles, non-colour-only meaning, accessible visuals, MathML/screen-reader/TalkBack and Telugu/Math layout tests. |
| `.agents/skills/security-privacy-review` | Included no direct external-LLM write access, no arbitrary code execution, typed visual payload validation, bounded workers, safe assets and billing/backup risk controls. |
| `.agents/skills/data-migration-safety` | Defined immutable source preservation, staged import, idempotent commit/retry, reconciliation and recovery requirements. |
| `.agents/skills/simplify-change` | Removed premature SaaS, enterprise, automation and analytics complexity from MVP 0. |
| `.agents/skills/documentation-adr-maintenance` | Recorded decision rationale, alternatives and the conditions for revisiting choices. |
| `.agents/skills/source-control-governance` | Preserved the default branch and kept the work on the existing review branch; host-only protections remain unverified. |
| `.agents/skills/change-request-workflow` | Updated the existing draft PR for owner review; did not merge it. |
| `.agents/skills/verification-loop` | Added math parser/render/accessibility parity acceptance evidence requirements; verified document links/sections and PR state. No application build or runtime tests are claimed because this is a documentation-only change. |

**Additional external guidance:** The `karpathy-guidelines` skill from [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills/tree/main/skills/karpathy-guidelines) was applied to keep assumptions visible, avoid overengineering and make the repository edit surgical. It is separate from the ELMS repository's `.agents/skills/` catalogue.

---

**Proposed product principle:** Build the smallest KVR Studies product that can reliably sell, deliver and improve exam preparation for real AP and Telangana learners. Let evidence and revenue earn the next layer of complexity.
