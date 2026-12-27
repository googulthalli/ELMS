# KVR Studies (ELMS Project) — Product Overall Features: Research-Backed Product Proposal

**Document:** Proposed product-level feature baseline  
**Revision:** 1.6 — full Biology, Physics, Geography, History and Polity renderer coverage  
**Version:** 1.0  
**Research snapshot:** 27 December 2026  
**Requirement revision:** date unverified  
**Status:** Proposed — requires product-owner approval before it becomes the implementation contract  
**Authority input:** [IDEATION/MVP 01 Full Scope Definition.md](../MVP%2001%20Full%20Scope%20Definition.md) — LMS Grade App, MVP 01 Final Scope Definition v3.0  
**Companion:** [Competitor Feature Matrix and Source Register](./COMPETITOR_FEATURE_MATRIX_AND_SOURCE_REGISTER_v1.0.md)

**Customer-facing brand and immediate release authority:** KVR Studies is the customer-facing brand; ELMS remains the engineering repository codename. The [KVR Studies Product Owner Direction and MVP 0 Scope](./KVR_STUDIES_PRODUCT_OWNER_DIRECTION_AND_MVP0_SCOPE_v1.0.md) resolves the operating model as one owner-operated academy and defines the immediate first-revenue release. Where this v1.0 research proposal conflicts with that MVP 0 addendum, the addendum governs immediate scope.

---

## Revision history

| Revision | Date | Summary |
|---|---|---|
| 1.0 | 2026-12-27 | Created the research-backed product feature proposal and initial source-linked product baseline. |
| 1.1 | 2026-12-27 | Integrated owner annotations, priority corrections and authority clarifications. |
| 1.2 | 2026-12-27 | Confirmed independently saleable subject-wise packages and the optional flat Mega Bundle. |
| 1.3 | date unverified | Added the controlled import, sanitisation, validation and manual-edit workflow. |
| 1.4 | date unverified | Integrated the external-LLM mathematical content and equation-rendering contract. |
| 1.5 | date unverified | Integrated semantic visual markup, typed visual capabilities and the zero-budget rendering strategy. |
| 1.6 | date unverified | Added subject-wise Biology, Physics, Geography, History and Polity renderer coverage. |

## 1. Executive decision

KVR Studies should be built as an **exam-first assessment, test-series commerce and learner-improvement platform**. It should not attempt to become a generic video-course LMS in its first release.

The competitor review confirms that Learnyst already sells a combined academy platform with timed mock tests, question pools, test series, question imports, analytics, sub-admin roles, payments, digital products, DRM and marketing. Graphy combines creator commerce with a central question bank and both practice quizzes and scheduled live tests. Classplus targets Indian coaching businesses with branded apps, course sales, live teaching and online assessments. Teachmint is a strong assessment and institution-workflow reference, with a question bank, scheduled examinations, mixed question formats and student/topic analysis. These capabilities are not all unique to ELMS; the product must meet the expected baseline while differentiating in the depth and reliability of exam preparation. [Learnyst mock tests](https://support.learnyst.com/overview-of-the-mock-test) · [Learnyst question pool](https://support.learnyst.com/overview-of-the-question-pool) · [Graphy question bank](https://help.graphy.com/support/solutions/articles/1060000132631-how-to-use-question-bank-in-your-course-platform-) · [Classplus features](https://classplusapp.com/app-features) · [Teachmint assessments](https://www.teachmint.com/en-us/online-assessment)

### Recommended product promise

> Create, publish, sell and operate high-quality exam practice products; deliver reliable exam-like attempts; and turn every attempt into actionable learner improvement and content-quality insight.

### KVR Studies differentiation

1. **Exam-session correctness:** accurate exam navigation, server-authoritative timing, reliable save/resume/submit, reproducible scoring and auditable answer-key versions.
2. **Question/content governance:** reusable, versioned question bank; exam blueprints; validation and approval workflow; import diagnostics; source and translation traceability.
3. **Useful performance intelligence:** actionable question, topic, section and learner insights—not just total marks and activity counts.
4. **Learner revision loop:** bookmarks, wrong-question review, notes and mastery states connected to entitlement and historical question versions.
5. **Commercially safe operations:** server-side entitlements, payments, pricing, coupons, audit logs, least-privilege staff access and data portability.
6. **India-ready learner experience:** responsive web delivery, selectable languages, regional payment methods, accessible typography and low-bandwidth resilience.

Do not try to beat competitors by matching every feature. Beat them at the workflows that matter most to someone preparing for a competitive exam.

---

## 2. Product strategy and assumptions that must be settled

### 2.1 Product category

The MVP v3.0 correctly positions ELMS as a test-preparation commerce and retention system, not just a test engine. Retain that positioning. The first-class objects remain:

- Mock Test
- Test Series, structured as Series → Set → Test
- Question Bank / Question Pool
- Bundle
- PDF Study Material / eBook
- Daily Free Test
- Learner Entitlement / Purchase / Order
- Bookmark / Revision Item
- Pricing Plan / Coupon
- Learner, Staff Role, Audit Event and Support Ticket

Course lessons, live teaching, community discussions, certificates and branded native apps are supporting capabilities only where the first launch buyer needs them. They must not displace the exam engine, question bank, scoring, commerce or learner analytics.

### 2.2 Owner-confirmed business model: one KVR Studies academy

The owner has clarified that the intended business is one KVR Studies website application and one KVR Studies Android application, operated by the owner to serve direct-to-learner exam-preparation demand in Andhra Pradesh and Telangana.

This is an **owner-operated single academy**, not multi-academy SaaS. The owner sells KVR Studies' own mock tests, test series, current-affairs assessments and digital study materials directly to learners. The website and Android app are two clients of one shared backend, catalogue, identity, payment/entitlement service and result system.

**MVP 0 exclusions:** no tenant provisioning, customer-created academies, white-label domains, academy-level billing, per-customer app builds or enterprise tenant administration. Do not introduce tenant-specific abstractions merely to preserve a hypothetical SaaS future. Revisit only after a separate business case and explicit owner decision.

The full MVP 0 scope, including the web/Android split and the first-revenue boundary, is in the [KVR Studies Product Owner Direction and MVP 0 Scope](./KVR_STUDIES_PRODUCT_OWNER_DIRECTION_AND_MVP0_SCOPE_v1.0.md).
 
### 2.3 Initial learner segment and exam catalogue

The initial market is competitive-exam aspirants in Andhra Pradesh and Telangana. The intended catalogue includes AP TET, TG TET, AP DSC, Telangana DSC, APPSC, Police Constable, Police Sub-Inspector and other relevant competitive examinations as content readiness and demand justify.

One shared application and exam taxonomy should support these exam families. However, **catalogue extensibility is not a promise that complete content for every exam ships in MVP 0**. The owner should launch the first one to three saleable exam streams for which question quality, explanations, pricing and support can be maintained.

Exam-specific question formats, marks, negative marks, time limits and navigation must be explicit. The NTA-style CBT interface is a template where appropriate, not a universal interaction contract for every exam.

### 2.4 Product governance rule

The existing MVP v3.0 remains the approved scope document until the owner accepts this proposal and merges approved changes into a revised scope. This proposal is a recommendation, not an automatic replacement for v3.0.

---

## 3. Product experience and main users

### Learner
Discovers free or paid exam products; registers; chooses a language; starts a practice or scheduled attempt; saves and resumes reliably; submits; receives a transparent result; studies permitted explanations; revises weak topics; bookmarks questions; and purchases relevant next practice.

### Content Admin / Question Editor
Owns question-bank quality, test construction and the controlled release calendar. Responsibilities include importing, creating, tagging, validating, translating, reviewing and versioning questions; assembling exams; previewing learner experience; scheduling publication; managing content availability windows; and monitoring question usage and defects.

The role also configures **content-drip releases**: create and validate tests ahead of time, place them in a series/set or release group, and assign a future publication/availability date or sequence. Learners may see an announced, locked or “available on” state where the product page permits it, but cannot start an unreleased test. A release schedule is distinct from an attempt timer and from learner entitlement validity. Editing a release schedule must not rewrite a submitted attempt.

Content Admin may also assemble single-subject packs and subject-wise products into a **flat subject bundle**. A future Mega Bundle may combine several independently sellable subject packs, but it must have an explicit product composition, price, discount, effective date, eligibility, refund and entitlement rule. Bundle contents and price must be snapshotted for orders so later catalogue edits do not silently change a completed purchase. Nested bundles and complex rule stacking remain a later capability.

Test-taking controls are part of the test/product configuration, not arbitrary per-admin actions. They include maximum attempts, one-time or repeat eligibility, opening/closing windows, per-learner availability, cooldown or retake delay where justified, time limit, late-entry policy, result/solution release, and any daily/series quota. All limits are enforced server-side and displayed clearly before purchase/enrolment and before the attempt.

### Commerce Admin
Owns product merchandising and transaction operations: creates products, price/validity plans, bundles and coupons; configures eligible payment methods; reviews orders, refunds, reconciliations and entitlement exceptions; and monitors product-level sales and conversion.

The commerce capability should support a staged **offer and conversion toolkit**, not an uncontrolled “all advanced methods” engine:
- Relevant next-product recommendations and post-purchase upsells, with clear price, included items, discount, validity and a fresh affirmative purchase action. No preselected add-ons, hidden recurring charges, false urgency or misleading savings.
- Cross-sell and subject-pack recommendations based on catalogue relationship and learner-selected exam interests. Behaviour-based targeting is a later, consent-governed capability.
- Flat bundle pricing, time-bounded campaign offers, coupon codes, limited-use campaigns and referral attribution, all with auditable rule evaluation.
- Checkout recovery only through permitted channels and only where a valid contact purpose and communication basis exist.
- In-app banners/announcements for product updates, release notices and relevant offers. Distinguish service notices from promotional messages; respect learner preferences, frequency caps, quiet hours and app-store payment rules.

Learner contact collection is **purpose-limited**. Collect only the minimum fields required for account, service, payment, support or a clearly disclosed optional marketing purpose. Verify the mobile number/email where necessary. Store separate, timestamped, revocable choices for promotional email, SMS/voice and WhatsApp or other channels; do not treat registration, a required phone number, purchase, or acceptance of service terms as blanket marketing permission. Provide preference review and unsubscribe/opt-out. Avoid collecting a WhatsApp number merely because it may be useful later.

### Support Agent
Finds a learner and the minimum order/attempt history needed for the assigned case; views the issue; performs specifically permitted support actions; and records what changed. Support access is not an implied finance, marketing-export or content-publishing permission.

### Owner / Super Admin
Owns commercial policy, staff accounts, role templates, approvals, risk exceptions and business reporting. Can create, invite, suspend and revoke sub-admin accounts; assign a predefined role or carefully scoped permission set; restrict access by product, learner group or operational area; and review activity. The owner retains the highest authority. A staff member must not grant themselves a higher role, approve their own privileged escalation, or erase the audit trail.

### Affiliate / Referral Partner
The programme may recruit relevant audience owners such as exam-preparation YouTubers, educators, WhatsApp/Telegram community administrators and social-media creators. Affiliates are independent distribution partners, not KVR staff and not data administrators.

Each affiliate receives an approved referral link and/or coupon. A requested custom coupon or campaign is submitted for owner/authorised commerce approval before activation. Attribution rules, commission basis, eligible products, attribution window, refund/chargeback treatment, payout threshold, holding period, disclosure obligations and prohibited promotion practices are written and accepted before the campaign starts.

The affiliate workspace is a tightly scoped dashboard showing only that affiliate's own links/codes, eligible clicks or attributed visits where lawfully measured, attributed orders, provisional/approved/reversed commissions, goals and payout history. It must never expose learner phone numbers, email addresses, individual test results, other affiliates' customer lists or unrestricted order records.

To support long-term performance, the programme may provide optional campaign goals, scheduled activity prompts, approved creative assets, product education, promotion calendars, training and transparent performance feedback. Benchmarks or leaderboards must use aggregate, appropriately anonymised figures and avoid exposing another affiliate's private earnings or personal data. Reward tiers should be based on verified eligible net sales and quality/compliance conditions—not spam volume, misleading claims, forced contacts or fabricated engagement. Owner and authorised affiliate managers receive programme-wide reports; affiliates see only their own account.

---
## 4. Final product feature catalogue

Priorities are relative to the first production-ready release, not promises that every item must ship in one sprint.

### 4.1 Learner identity, onboarding and exam catalogue

**P0 — Launch essentials**
- Secure registration, login, logout, password recovery and session management.
- Learner profile with verified contact channels, exam preferences and configurable demographic/custom fields where justified.
- Language preference selected by the learner; never silently change language based on location or browser.
- Public catalogue and product pages with exam, subject, description, eligibility, syllabus coverage, test count, validity, price, preview and access terms.
- Search/filter by exam, category, subject, product type and availability.
- Free product enrolment without a payment step.
- Order/enrolment history, entitlement state and support entry point.
- Responsive mobile-first web user experience.

**P1**
- Saved learning goals, target exam date and optional reminder schedule.
- Learner groups/cohorts and batch-level access where operating needs justify them.
- Referral registration and invitation flow.

**P2**
- Full multi-academy/tenant discovery marketplace, cross-academy profile or public social/community features unless validated by the commercial model.

### 4.2 Question bank and content governance

**P0**
- Canonical Question Bank / Question Pool independent of individual tests.
- Taxonomy: exam, subject, topic, optional subtopic, language, difficulty, question type, source, syllabus/version and tags.
- Question body, instructions, options/answer, explanation/solution, marks, negative marks, media and accessible mathematical content using versioned TeX source plus a common structured content representation. Support controlled semantic visual markup and typed visual objects for charts, plots, geometry, reasoning diagrams and syllabus-driven STEM figures.
- Reuse references: tests reference question versions; they do not silently copy mutable content.
- Immutable question-version snapshots for published attempts and historic reports.
- Content states: Draft → Needs Review → Approved → Published/Reusable → Retired. A question must not enter a live test without required validation/review.
- Duplicate detection with human choices: skip, merge, replace by new version or allow duplicate with reason.
- P0 Excel/CSV import using a published, versioned canonical template for human- or external-LLM-produced files; field mapping; isolated parsing; file, row, markup, equation and enabled-visual validation; safe automatic sanitisation; row-level diagnostics; duplicate review; in-app manual correction; re-verification; preview; and explicit, auditable commit. Preserve the original upload unchanged. External LLMs do not contact the website/app, call APIs or write directly to the database.
- Manual question authoring and editing in the same canonical question editor used by the import review workspace. Support the question types needed for the first exams, answer choices/correct-answer controls, explanations, marks, negative marks, tags, difficulty, language, the same KVR semantic-markup and typed-visual model used by imports, and the same validated math-content model.
- Import jobs must be resumable and idempotent: retrying an upload or commit must not create duplicate questions. A new import defaults to creating draft questions; updating an existing question requires an explicit match/update choice and creates a new question version.
- Bulk export of questions with answer, explanation, marks, difficulty, tags, question type and source metadata.
- Usage list and basic question health: tests using the question, attempts, correct/wrong/skip rate and last use.
- Grouped questions for passages/shared stimulus/instructions where a target exam requires it.
- Source/rights field and author/reviewer attribution for defensible content provenance.

**P1**
- DOCX/Word importer using a published structured template and the same staged validation, sanitisation, row/question editor, re-verification and commit controls as Excel/CSV. Support embedded images only through the validated media pipeline; preserve source references and report unsupported formatting. Add PDF extraction only after testing representative real files.
- AI-assisted draft extraction/normalisation from poor source material. AI output remains Draft and cannot be auto-approved or published.
- Translation workflow with separate language versions, reviewer and alignment to the same canonical concept/question version.
- Question-level review comments, approval queue and question change impact report.
- Rich item analysis, discrimination/difficulty indicators where statistically meaningful.

**P2**
- OCR for scanned books and exam papers at scale; automated content generation; large-scale external question sourcing; question marketplace.

#### Import, sanitisation and manual correction workflow

The import experience is a controlled editorial workflow, not a direct spreadsheet-to-live-question shortcut. The P0 sequence is:

1. **Choose a target and template.** The operator selects the destination question pool, exam/subject scope and a versioned Excel/CSV template. The system explains required/optional columns, accepted question types, answer-key representation, marks, negative marks, supported media and time-field units. A mapping step detects known header aliases; unknown, duplicated or ambiguous columns require an explicit mapping rather than being silently discarded.
2. **Upload and protect the source.** Validate file signature as well as extension, size, structure and row count. Reject malformed, encrypted or unsupported files. Reject macro-enabled workbooks; never execute macros, formulas, external links or embedded scripts. Parse the file in an isolated worker with resource/time limits. Retain the original upload as an immutable, access-controlled import artefact with a content hash, actor, timestamp, template version and parser version. Discard/retention follows the configured data-retention policy.
3. **Create a safe working copy.** Parse into typed question records; do not use spreadsheet rendering as the source of truth. Apply deterministic, visible sanitisation to a separate working copy: normalise line endings and safe outer whitespace; apply Unicode NFC only where verified; preserve Telugu combining marks, ZWJ/ZWNJ, mathematical symbols, LaTeX delimiters and meaningful text spacing; allow-list supported rich-text markup; remove executable/scriptable markup, event-handler attributes and unsafe URL schemes; and validate media by actual file type, dimensions and size. Do not run external content. Show every content transformation that could affect the preview.
4. **Validate fields and relationships.** Run schema, question-type, answer-key, mark, taxonomy, media, language, group/reference and duplicate checks at both row and field level. Distinguish blocking Errors, reviewable Warnings and informational notices. Provide the exact row, column/field, reason and suggested correction. Exact and likely duplicates are flagged for human resolution; they are never silently deleted or merged.
5. **Correct in the import workspace.** Provide both a spreadsheet-style batch view and a full question editor. The operator can open a flagged row, edit the question/instruction, choices, correct answer(s), explanation, question type, marks, negative marks, tags, difficulty, language, answer-time hint and media/alt text; add a missing question; exclude a row from this batch; or apply safe bulk metadata edits to selected rows. The operator can preview the learner-facing question, including Telugu/English text, formatting, equations and images, before commit. Editing the working copy never changes the original file.

**Professional review-workspace UX:** show a persistent import-job header with source file, destination, template/parser version, current stage, progress and counts for Errors, Warnings, valid, corrected, duplicate and excluded rows. Provide filters for All / Errors / Warnings / Valid / Duplicates / Excluded, a “next issue” navigator, row and field anchors, plain-language correction guidance, and a side-by-side view of original cell value versus sanitised/editorial value. Keep the review table and full editor connected so an edit updates the row status. Preserve unsaved corrections as a draft, show a clear unsaved-change state, and make the final action explicit: Save corrections, Re-verify, Preview, then Commit selected rows. Use keyboard-operable controls, programmatic labels and accessible status/error announcements. Do not represent a batch as committed until the server confirms the commit.
6. **Re-verify and commit.** Re-run all affected field, cross-field and cross-row checks after an edit. Errors always block commit. Warnings must be visibly reviewed and explicitly accepted with an actor and reason by an authorised reviewer; warnings are never hidden. Show totals for imported, valid, corrected, excluded, duplicate, warning and blocked rows. Commit only the selected, validated rows as Draft/Needs Review in one auditable, idempotent operation. Publishing to a reusable pool or live test remains a separate authorised action.
7. **Report and recover.** Produce a downloadable error/correction report with source row, field, issue code, severity and final disposition. Preserve the import job's source hash, mappings, sanitisation events, manual edits, re-verification result and commit reference. A failed or interrupted job can resume without duplicating already committed records.

**Import job lifecycle:** Received → Security Checked → Parsed → Mapped → Sanitised → Validated → Needs Review / Ready to Commit → Committed as Draft/Needs Review. Failed and Cancelled are explicit terminal states. Every transition records an actor or system component, timestamp and outcome. A job can resume from a safe checkpoint; it cannot skip validation or manual review by retrying.

**Automatic sanitisation boundary:** sanitisation is for safe representation and deterministic formatting normalisation, not semantic correction. Never auto-change the question meaning, correct option, option order, answer key, marks, negative marks, subject/topic, language, difficulty or exam rules. Never silently replace unknown difficulty values with a default, infer a correct answer, invent missing options, translate text, or rewrite mathematical expressions. Uncertain or lossy cases become visible review issues. The author remains responsible for semantic correctness.

**Time and duration validation:** use explicit canonical fields and units. Store optional question-level guidance as integer AnswerTimeSeconds; accept a legacy time string only when the template declares its format (for example, seconds or MM:SS). Reject ambiguous numeric/time serial values rather than guessing. Validate positive values and configured bounds for the question type. Keep TestDurationSeconds in the test/exam-template configuration, separate from per-question Answer Time; never derive the actual exam timer by summing question hints. Any imported scheduled timestamps must include an explicit offset or a declared academy timezone and must pass chronological checks. The server's test timer remains authoritative.

**Mathematical notation and external LLM authoring:** use TeX/LaTeX as the portable source language, not raw HTML, formula images or renderer-specific markup. The canonical authoring delimiters in XLSX/CSV text cells are **\(...\)** for inline mathematics and **\[...\]** for display equations; dollar delimiters are not canonical because dollar signs are also used for currency. The import parser converts these strings to a versioned structured content representation and validates every expression before commit. The recommended first renderer is one pinned KaTeX package using visual HTML plus MathML output, safe untrusted-input settings and locally bundled assets. The website and Android app share the same content and rendering contract; they must not implement separate equation grammars. External LLMs only produce the versioned XLSX/CSV hand-off file and have no direct app/API/database access. Syntax validation does not prove mathematical correctness: a human reviewer must check derivations, units and answer keys. See the normative [KVR Math Equation Content Contract v1.0](./KVR_MATH_EQUATION_CONTENT_CONTRACT_v1.0.md) for the full authoring, storage, validation, rendering, accessibility and acceptance requirements.

**Educational visual authoring and rendering:** allow external LLMs to use a versioned, app-independent KVR Educational Markup subset for semantic formatting (key concepts, definitions, worked examples, exam tips, common mistakes and warnings). KVR maps semantic roles to its accessible themes; the LLM does not set CSS, arbitrary colours or app components. The visual content model must explicitly cover Biology (cells, anatomy, life cycles, DNA/sequence tracks and phylogenetic/molecular visuals), Physics (vectors, motion/force/ray diagrams, circuits, fields, waves, graphs and optional simulations), Geography (physical/political maps, spatial distributions, map reading, routes and geographic data), History (timelines, dated historical maps, dynasty/succession trees and event/cause networks), and Polity (constitutional hierarchy, government structures, legislative/election workflows, federal relations and sourced representation maps). Use shared typed schemas and subject-specific validation; do not assume one Python library renders every domain. Generate static visual assets through trusted local renderers during import/review/publication preparation, not per learner view. Do not execute LLM-generated HTML, CSS, JavaScript or Python. See [KVR Educational Content and Visual Markup Contract](./KVR_EDUCATIONAL_CONTENT_AND_VISUAL_MARKUP_CONTRACT_v1.0.md) and the reusable [External LLM Authoring Prompt Module](./KVR_EXTERNAL_LLM_AUTHORING_PROMPT_MODULE_v1.0.md).

**Subject-wise Python renderer strategy:** Matplotlib and a KVR-controlled SVG primitive renderer form the initial static foundation. Biology can selectively use Biopython for sequence/data handling, DNA Features Viewer for sequence feature maps, ETE for phylogenetic trees after GPL-3.0 review, RDKit for molecular structures and PyVista for justified 3D. Physics can add SciPy/SymPy behind restricted numeric/symbolic schemas, Schemdraw for circuits, Manim for batch animation and PyVista/VPython for optional 3D. Geography can use GeoPandas, Cartopy, Shapely, pyproj and Rasterio for sourced map geometry/projections; Folium/Leaflet is optional interactive output with separate tile-provider rules. History can use Matplotlib timelines, Graphviz/NetworkX event/succession diagrams and dated GeoPandas/Cartopy maps. Polity can use graph/flowchart schemas and sourced GeoPandas/Plotly election or representation visuals. History and Polity do not need one monolithic subject-specific library: shared visual grammars are more maintainable. Distinguish analysis/data libraries from actual renderers and review all code, native dependencies, data and tile licences. Do not execute arbitrary content-author code, call paid render APIs or run Python on every learner question. See [KVR Zero-Budget Rendering and Hosting Strategy](./KVR_ZERO_BUDGET_RENDERING_AND_HOSTING_STRATEGY_v1.0.md).

**Benchmark and differentiation:** Learnyst's official help documents Excel template import followed by error/missing-field review, Re-Verify and Publish; its Word import documents per-question Error/Warning counters, issue markers, question exclusion and re-verification; and its Question Pool supports manual creation/editing of question text, choices, correct answers, explanations, marks, difficulty and tags. Its public documentation does not establish automatic content sanitisation. KVR should match the visible review/edit/re-verify workflow and add a documented, source-preserving sanitisation and integrity boundary rather than claiming Learnyst provides that function. See the companion [Competitor Feature Matrix and Source Register](./COMPETITOR_FEATURE_MATRIX_AND_SOURCE_REGISTER_v1.0.md).

**Design rule:** support only the question types required by the initial exam catalogue. A configurable type system is useful; implementing every drag/drop, multi-input, graphical and essay format before validating demand is not.

### 4.3 Test design, blueprint and publishing

**P0**
- Test templates for exam rules: duration, sections, question count, maximum marks, scoring, negative marking, section rules, navigation rules, calculator/instructions and result release.
- Test builder supports fixed/manual selection and a deterministic blueprint.
- Blueprint can define subject/topic/difficulty quotas and selection rules from approved pools.
- Preview candidate view before publish.
- Draft, scheduled, published, paused and retired states.
- Start window, close window, timezone, attempt limit, late-entry behavior and result/solution release policy.
- Question/order/option randomization controlled by template; retain the exact served order for each attempt.
- Test versions are immutable once published to an active attempt; changes create a new version.
- Test instructions and candidate declaration before starting.

**P1**
- Random paper generation from approved pools at scale; parallel paper sets.
- Practice mode with immediate answer/solution reveal when product policy allows.
- Re-attempt, sectional test and adaptive practice templates.
- Teacher-reviewed subjective questions and manual evaluation queue.

**P2**
- Large-scale psychometric calibration, adaptive computer testing and automated item response models.

### 4.4 Exam delivery engine — the core reliability differentiator

**P0**
- Exam-like question palette states and symbols, including Not Visited, Not Answered, Answered, Marked for Review and Answered & Marked for Review.
- Save & Next, Mark for Review & Next, Clear Response, section navigation and direct question jump.
- Persistent Bookmark is separate from attempt-level Mark for Review.
- Server-authoritative start/end time and server-side automatic submission at timeout.
- Auto-save of answer changes with visible acknowledgement and retry state.
- Safe resume after browser refresh, connection loss or temporary device sleep, subject to test policy.
- Idempotent answer-save and submit operations; duplicate network requests must not create duplicate submissions.
- Conflict handling when the same attempt is opened on multiple devices/tabs.
- Preserve exact question version, question order, selected options, timing, answer changes and scoring-rule version for each attempt.
- Reconnection state, clear warnings, accessible controls and no silent loss of selected answers.
- Attempt state machine and auditable transitions: created, started, in progress, submitted, auto-submitted, evaluated, invalidated/reopened only by authorized action.
- Enforce attempt limit, test window and entitlement on the server.
- Automated scoring for objective question types with configurable rounding and negative marks.
- Distinguish unanswered, unanswered-but-marked, answered-and-marked, invalidated and not evaluated states.
- Time taken at attempt, section and question level where practical.

**P1**
- Proctoring signals such as suspicious session/device changes, tab focus loss or unusual patterns, subject to privacy, proportionality and false-positive review.
- Manual paper-based / offline quiz upload and evaluation if actual customer segment needs it.
- Multiple-device resilience and exam load testing at the expected peak.

**P2**
- Remote invigilation, webcam/AI proctoring and high-stakes biometric identity checks. These involve significant privacy, legal and false-positive risk and must not be treated as a default feature.

**Non-negotiable acceptance:** no answer loss in the agreed fault-injection test set; no client-side-only timer or entitlement; one final submission per attempt; reproducible historical scoring.

### 4.5 Test Series, sets and learner progression

**P0**
- Canonical Series → Set → Test structure.
- Test types within each set: full-length mock, sectional test, topic test, previous-paper practice or daily challenge.
- Product page shows complete contents, published/unpublished state, test availability, validity and access rules.
- Learner sees progress across tests: not started, in progress, completed, expired/locked.
- Series dashboard: score, accuracy, completion and attempt status per test.
- Validity by relative duration or fixed expiry date.
- Access checks at product/test/attempt/solution access time.
- Preserve submitted results when the series expires or content is archived.

**P1**
- Recommended next test based on weak subjects or incomplete sections.
- Optional cohort-level comparative insights with minimum sample threshold and privacy controls.
- Learning path across related series and PDFs.

**P2**
- Complex prerequisite graphs, branching curricula and fully adaptive learning paths.

### 4.6 Results, review and exam analytics

**P0 — Candidate report**
- Total score, maximum marks, correct, incorrect, unanswered, accuracy and time.
- Question-by-question result with question version, answer given, correct answer, marks earned/lost and explanation according to entitlement.
- Section-level score/time and topic/subject breakdown, provided questions are correctly tagged.
- Clear display of scoring method, negative marking, rounding and evaluation status.
- First attempt vs latest attempt distinction; retakes must not overwrite previous reports.
- Basic series trend across completed tests.
- Review answer key and explanations only when the product's release/entitlement rules allow them.

**P0 — Owner/content insights**
- Question Answer Distribution: correct/wrong/skip proportions.
- Questions with unexpectedly high wrong/skip rate.
- Section performance and average time.
- Test completion and attempt distributions.
- Content correction workflow for suspected wrong answer keys or ambiguous questions.
- Basic subject/topic weaknesses when tag quality and sample size are sufficient.

**P1**
- First-attempt vs latest-attempt improvement; learner progress over a time window.
- Cohort comparisons and percentile with minimum eligible cohort size, explicit cohort identity and appropriate privacy.
- More detailed question discrimination and content-quality reporting.
- First-attempt cohort analysis for question/assessment quality.

**P2**
- Public ranking, All India Rank, national percentile or public learner leaderboard. Do not present a statistically weak sample as meaningful national ranking.

### 4.7 Learner revision system

**P0**
- Persistent My Bookmarks list across tests and products.
- One bookmark per learner/question version lineage (the canonical logical question ID), with a unique database constraint.
- Auto-inherit subject, topic, difficulty and source test.
- Personal note; status Active / Mastered / Archived.
- Filter by subject/topic, and see counts.
- Bookmarking never changes the exam attempt's Mark for Review state.
- Historical bookmark resolves to the relevant question snapshot; if legally/operationally unavailable, preserve note and show a retired-content state.
- Entitlement check when revealing full stem/solution; bookmark is not an access licence.

**P1**
- Wrong-answer review queue, retry selected questions, mixed revision quiz and mastery progress.
- Spaced scheduling as a simple reminder rule, not a full algorithm at first.

**P2**
- Full spaced-repetition engine and adaptive memory algorithms.

### 4.8 Product catalogue, pricing, payments and entitlements

**P0**
- Sellable products: single mock test, test series, PDF/eBook, free product, and **standalone subject-wise packages**. Each subject package is its own catalogue product and can be discovered, priced, purchased, entitled, renewed/expired and reported independently; it is not available only as a component of a Mega Bundle.
- Optionally offer a simple flat multi-subject Mega Bundle as a separate discounted product when the included packages and pricing are ready. It combines selected independently sellable subject packages in one non-nested offer; buying the Mega Bundle is optional and does not remove or hide the individual subject purchase options.
- One-time purchase and free enrolment.
- Product preview and locked-content description.
- Pricing plan lifecycle: Draft → Publish → Lock; clone to change a published price.
- Scheduled content release/drip for pre-created, reviewed tests or test groups: publish date/time, sequence, visibility state and learner-facing availability. Keep content-release time independent from test start/end windows and entitlement expiry.
- Server-authoritative test-access controls: maximum attempts, retake eligibility, per-learner limits, cooldowns where configured, start/close windows, late-entry policy, result-release timing and any series/daily quota. Disclose material limits before purchase and enforce them atomically on the server.
- Basic coupon codes: fixed amount or percentage; start/end; product/plan scope; total/per-user redemption limit; usage ledger.
- One straightforward coupon application policy. Do not ship an exhaustive stacking optimiser at launch.
- Payment gateway adapter for a selected India-capable provider, with order creation, payment status, refunds and payment webhooks.
- Idempotent webhook processing, payment reconciliation and auditable order status.
- Entitlement service as the only authority for digital content access. Entitlement derives from server-side grant sources, not client state.
- Grant sources: purchase, free enrolment, subscription (future), trial, owner grant and promotional grant; start/expiry/revocation.
- Access decision returns reason and support-safe reference; do not leak payment/security information.
- Signed or protected delivery for paid PDFs, short-lived access token, download/view policy and expiry.
- Order history, invoice/receipt and refund status.

**P1**
- Autopay subscriptions after payment-gateway mandates, retries, cancellation, grace periods and reconciliation are proven.
- Additional bundle merchandising and campaign-specific flat package combinations beyond the simple optional Mega Bundle. Keep every package's contents, price, eligibility, refund terms and entitlement grant explicit; treat composition and price as an order-time snapshot.
- Approved coupons and referral codes with scope, usage limits, attribution rules and a redemption ledger.
- Basic affiliate/referral programme after direct sales, refund handling and margin reporting are stable: application/approval, unique link/code, referral attribution, eligible-net-sales commission, refund/chargeback reversal, hold/approval, payout ledger and a least-privilege affiliate dashboard.
- Honest product recommendations, cross-sells and post-purchase upsells with clear terms and an explicit learner purchase action. No preselected add-ons, deceptive scarcity, hidden recurring charges or misleading discount reference prices.
- Basic in-app promotional placements and campaign measurement, with learner-controlled preferences, purpose/consent records, frequency caps and channel policy checks.
- Abandoned-checkout recovery only where the contact purpose, lawful basis, channel preference and applicable communication rules permit it.
- Print add-on order capture and a third-party fulfilment adapter if demand is validated.

**P2**
- Nested Mega Bundles and complex bundle-of-bundle rules, sophisticated promo optimisation, global pricing/multi-currency and multi-level marketplace commissions.
- Advanced behavioural/predictive targeting, automated multi-channel journeys and complex loyalty/reward engines.
- Warehouse, stock management and complex returns are out of scope unless physical products become a core business.

**Entitlement rule clarification:** grants from different independent sources should be OR-composed: any valid active grant can provide access. Within a single bundle grant, the child product's access is capped by the bundle validity and the product's own restrictions (the effective expiry is the earlier applicable expiry). A later direct purchase must not be accidentally shortened by an unrelated bundle's expiry.

### 4.9 Learner management and staff operations

**P0**
- Learner search and filters by contact, date, product, status, last active, purchase and attempt.
- Single learner profile with orders, entitlements, attempts, results, bookmarks, consent/privacy state and support cases.
- CSV export with role-based permission, filters reflected in export, export history, actor, timestamp, record count and expiring download link.
- Bulk learner import with duplicate handling and import report.
- Group creation from filtered lists.
- Owner-controlled staff lifecycle: invite/create, verify, suspend and revoke sub-admin accounts; assign named role templates and narrowly scoped permission overrides.
- Explicit role/permission matrix for Owner, Content Admin, Commerce Admin, Support Agent and any approved affiliate manager; deny by default and scope access by function/resource where applicable.
- Affiliate identity and own-account reporting are separate from staff administration. Affiliates do not receive staff privileges.
- Scope restrictions by assigned products/cohorts/groups where those concepts exist.
- Before/after audit log for privileged actions; actor, timestamp, source, entity, reason and immutable event reference.

**P1**
- Custom learner fields with field-level privacy settings and a documented purpose/retention rule.
- Scheduled reports and carefully scoped data export API.
- Channel-specific, timestamped, revocable marketing preferences for optional email/SMS/voice/WhatsApp and in-app promotional messages; channel/consent status is checked before each campaign.
- CSV enrolment import with group/product assignment.
- More granular approval workflows.

### 4.10 Admin dashboards

**P0 — Owner**
- Today/period sales, purchases, payment failures, refunds and outstanding reconciliation.
- New registrations, first attempt, active learners and learner inactivity segments.
- Free-to-paid funnel with source and attribution where measured.
- Upcoming tests, active tests, failed/auto-submitted attempts and test completion health.
- Worst-performing questions/topics and content issues.
- Expiring entitlements, support queue and privacy/export requests.
- Audit and operational alert summaries.

**P0 — Content Admin**
- Import queue, draft/review/published questions, duplicate/invalid counts, question usage and content quality.

**P0 — Commerce Admin**
- Orders, payment exceptions, refunds, coupon redemption, pricing plans and product-level sales/conversion. Affiliate commissions appear only after the P1 affiliate programme is enabled.

**P1 — Affiliate programme dashboards**
- Affiliate: own link/code, attributed visits/orders, provisional/approved/reversed commissions, goals and payout status only.
- Owner/authorised affiliate manager: applications, approval queue, campaign/link/code status, aggregate performance, commission liability, holds/reversals, payout review, compliance flags and audit history.
- No affiliate can view another affiliate's private performance or any learner's personal contact details or assessment records.

**P0 — Support Agent**
- Assigned tickets and minimum necessary learner/order/attempt view; no financial/configuration/content-edit access unless explicitly granted.

**P1**
- Scheduled dashboard report delivery, custom widget builder and deeper campaign analytics.

Dashboards should answer a decision question. Avoid meaningless activity charts that cannot trigger an action.

### 4.11 Notifications and support

**P0**
- In-app notification centre and essential transactional email: account/security, payment receipt, access grant, test schedule/change and result readiness.
- Notification preferences, unsubscribe/opt-out where applicable and delivery status.
- Quiet hours and frequency caps for engagement/promotional notifications.
- Separate transactional/service notices from promotional content in templates, event types and reporting; promotional messages require the applicable purpose/consent/preference checks. A promotional message must not be disguised as a service notification.
- In-app support request with ticket ID, category, status, assignee, history and secure attachment handling.
- Shared email support workflow and visible response expectations.

**P1**
- Browser push/FCM integration, privacy-reviewed learner segments and campaign scheduler.
- Manual WhatsApp Business contact support; do not assume WhatsApp API delivery is free.
- Telegram opt-in bot for daily practice or reminders.
- WhatsApp Business Platform automation only after message pricing, consent, template categories, 24-hour service window and operating policy are verified.

**P2**
- Full external helpdesk synchronisation and AI support agent. Human escalation remains available.

**Marketing and messaging guardrails:** The platform stores the source, wording/version, timestamp, channel and status for each applicable marketing preference or consent; supports withdrawal/opt-out; suppresses ineligible recipients before dispatch; and records campaign/template/provider outcomes. Before bulk SMS or voice campaigns, complete applicable TRAI/TCCCPR sender, header, template and consent requirements with the telecom provider. WhatsApp and other providers have separate terms, templates, opt-in and pricing rules that must be checked before activation.

### 4.12 PDF and content protection

**P0**
- Sell PDFs/eBooks as standalone products and in test-series/bundle catalogues.
- Chapter/section structure, sample preview and product validity.
- Protected viewer/download URL tied to entitlement.
- Basic watermarking where feasible; clear download restrictions and access logging.

**P1**
- Per-user watermark, device/session limits, DRM integration after cost/compatibility evaluation and a supported-device matrix.
- More detailed piracy monitoring and export controls.

**P2**
- High-cost multi-platform DRM, device-specific hardware security, offline protected content, watermark forensic service.

**Truthful product claim:** content protection deters casual redistribution and raises the cost of piracy; it cannot guarantee that every screen, camera or device capture is impossible. Learnyst itself documents different DRM levels and browser/software limitations. [Learnyst DRM overview](https://support.learnyst.com/learnyst-drm-protect-your-course-videos-from-screen-recording-and-piracy)

### 4.13 Languages, accessibility and device support

**P0**
- Responsive learner exam player and admin UI for supported phone/tablet/desktop sizes.
- Language selection at profile or exam level; changing question language must not reset attempt state.
- Unicode-safe question and explanation authoring, font fallback and mathematical notation.
- Keyboard-operable exam navigation, visible focus, accessible names, sufficient contrast, readable error states and screen-reader labels.
- Locale-aware date/time, numbers and currency.
- Support English plus the actual language(s) required by the first released exam catalogue. Do not assume one language automatically.

**P1**
- Side-by-side language view where one exam requires bilingual wording.
- Better transliteration/translation review and glossary controls.
- Extended accessibility testing with assistive technology and representative devices.

**P2**
- Fully offline native app and language-specific speech interfaces.

### 4.14 Privacy, security and governance

**P0**
- Data inventory: what is collected, why, who can access it, which system stores it and how long it is retained.
- Purpose-specific privacy notices and consent/choice records where consent is the appropriate legal basis; do not use one blanket checkbox as a substitute for a lawful data-processing design.
- Age/child-safety handling, account recovery, access/erasure request intake, retention/deletion policy and audit evidence.
- Least privilege and server-side authorization at every protected endpoint.
- Tenant boundary enforced at server/database query level if multi-academy SaaS is chosen.
- Encryption in transit, secure credential storage, secrets redaction, secure upload validation and rate limiting.
- Security logs separated from privileged business audit events.
- Backup/restore rehearsal, data-integrity checks and incident handling.
- Export/download authorization and expiration.
- No production learner data in development or AI-evaluation fixtures.

**Legal timing note:** The DPDP commencement notification dated 13 November 2025 phases provisions rather than bringing every substantive obligation into force on the same date. The notification schedules several core obligations for 18 months after publication (13 May 2027) and specified other provisions earlier. Build privacy-by-design now, but obtain Indian legal counsel to map the exact sections/rules applicable at launch and to each data practice. This document is product planning, not legal advice. [Official Gazette commencement notification](https://egazette.gov.in/WriteReadData/2025/267647.pdf#page=2)

### 4.15 Integrations and external services

**P0**
- Payment gateway adapter selected after a cost, settlement, webhook, refund, mandate and support comparison.
- Email delivery and transactional templates.
- Basic web analytics and event capture with a documented event dictionary.

**P1**
- Google/Apple social sign-in or OIDC consumer login as required.
- SAML SSO for institutional identity providers only after institutional demand and support ownership are clear.
- REST API and webhooks for approved order, learner, product and test events.
- WhatsApp/Telegram integration and selected CRM/automation connectors.

**P2**
- SCIM, LMS standards/SCORM/LTI, broad marketplace integrations and multi-provider integration hub unless the business model requires them.

---

**Immediate-scope precedence:** The P0/P1/P2 catalogue in this research proposal is the broad strategic recommendation, not a commitment to ship every P0 item before revenue. The owner-directed [MVP 0 scope](./KVR_STUDIES_PRODUCT_OWNER_DIRECTION_AND_MVP0_SCOPE_v1.0.md) is the controlling first-revenue scope. For MVP 0, Android learner access and independently sellable subject-wise packages are included. A simple one-level flat multi-subject Mega Bundle is an optional additional offer when its package composition, price and entitlements are ready; it never replaces individual subject purchases. Enterprise SSO, multi-academy SaaS, complex subscriptions, nested bundles, affiliate operations, advanced marketing automation and print fulfilment remain deferred unless the owner explicitly changes the plan. Basic scheduled test publication and simple attempt limits remain distinct from these commerce expansions.

## 5. Recommended release priority

### P0 — First commercially usable release
The first release must be coherent end-to-end. It should include:

1. Learner auth/profile, product catalogue and responsive exam UX.
2. Question bank with taxonomy, versions, approval and Excel/CSV bulk import.
3. Exam templates/blueprints and reliable exam attempt delivery.
4. Test Series → Set → Test with scheduling and validity.
5. Candidate score report and subject/topic/question analytics.
6. Bookmarks and wrong-question revision basics.
7. PDF/eBook products and protected access.
8. One-time payment, free enrolment, basic coupon, flat bundle and server-side entitlements.
9. RBAC, scoped support access, audit events and learner export.
10. Owner/content/commerce/support dashboards with decision metrics.
11. In-app support ticket + essential email.
12. Privacy/security controls, backup/restore and load-test evidence.

**P0 exit rule:** no launch unless a learner can discover a product, register, obtain correct entitlement, take a test without losing answers, receive a reproducible result, access allowed solutions, and the owner can reconcile payment/content/attempt records.

### P1 — Competitive expansion after reliable launch
- DOCX/AI-assisted import (human approval required).
- Richer exam types and multi-language review controls.
- Independently sellable subject-wise packages, plus an optional flat multi-subject Mega Bundle that combines selected packages at a disclosed discount. Individual subject packages remain purchasable outside the Mega Bundle.
- Commerce toolkit: honest upsell/cross-sell recommendations, campaign coupons, consent-governed in-app promotion and channel-aware campaign reporting.
- Affiliate programme: application/approval, unique code/link, transparent commission policy, refund-aware ledger, own-account dashboard and owner/manager reporting.
- Subscription/autopay only after mandates, retries, cancellation and reconciliation are proven.
- Cohort/percentile insights with sample-size/privacy controls.
- Learner groups, custom fields, scheduled reports and APIs.
- Push campaign segmentation, WhatsApp/Telegram support.
- SAML SSO / SCIM where institutional contracts justify them.
- Per-user watermarks, stronger DRM and device policies.
- Print fulfilment if demand exists.

### P2 — Strategic scale bets
- Multi-academy SaaS, self-service school provisioning and white-label mobile apps if approved business model.
- AI tutor, AI study plan, adaptive exams and question generation with quality gates.
- Spaced repetition engine, gamification, public rank and large-scale marketplace.
- Live classes, course community, SCORM/LTI, advanced analytics and enterprise integrations if customer evidence supports them.

---

## 6. Resolved corrections and decisions against the earlier MVP v3.0 inventory

The following corrections are incorporated in this research proposal. They must be reflected in the canonical implementation contract before implementation begins.

| ID | Current scope issue | Recommendation |
|---|---|---|
| D-01 | Section 16 says SSO is out of scope while Sections 21 and 24 call SAML/OIDC SSO P0. | Split consumer login (OIDC/social login) from institutional SAML SSO. Keep enterprise SAML/SCIM P1/P2 unless a signed buyer requirement makes it P0. |
| D-02 | Nested Mega Bundles and complex flattened entitlement logic are proposed too early. | Keep subject packages independently sellable. A simple one-level optional flat Mega Bundle is permitted where ready; defer nested bundles and complex entitlement/discount rules until basic grant and expiry rules are proven. |
| D-03 | Print fulfilment integration is P0 but warehouse/logistics is out of scope. | Make print product/order capture P1 only after demand and a reliable fulfilment partner are verified. No inventory/warehouse in MVP. |
| D-04 | Subscription autopay is P0. | Launch one-time payment/free enrolment first unless UPI Autopay is a validated commercial requirement. Preserve plan/grant abstractions for later. |
| D-05 | Consent is shown as required for every data category. | Replace with purpose/data inventory, appropriate lawful basis, specific notices/choices and counsel-reviewed handling. A single blanket consent cannot solve every legal purpose. |
| D-06 | Bundle validity language uses an “intersection” in a way that may accidentally cap independent purchase grants. | OR across independent valid grants; apply the earliest applicable expiry only within one bundle grant chain. |
| D-07 | NTA-style behavior may be assumed across all exams. | Make exam template the rule source. NTA mode is one template, not a universal fixed behavior. |
| D-08 | Rank/percentile can mislead for small cohorts. | Gate with minimum cohort size, identify the comparison group, protect learner identity and make public ranking opt-in. |
| D-09 | DRM/screenshot controls can be read as absolute prevention. | Describe as deterrence, access restriction and evidence; do not promise impossible total anti-capture protection. |
| D-10 | Import scope is broad (XLSX/CSV/DOCX/TXT and AI) for first launch. | P0 Excel/CSV with excellent preview/validation; DOCX and AI parsing later. |
| D-11 | Data model table is only a delta from v1.0 and may be read as a full canonical schema. | Maintain one consolidated canonical entity/data dictionary before schema freeze. |
| D-12 | Tenant/business model not explicit. | Resolved by the owner direction: one KVR Studies academy; no customer-facing multi-tenant SaaS in MVP 0. |
| D-15 | Role labels do not define delegation boundaries. | Owner-created sub-admins use deny-by-default named roles and scoped permissions; every role grant/revocation and privileged action is audited. Affiliates remain external, isolated referral accounts—not staff sub-admins. |
| D-16 | Content creation time, release time, test window and learner entitlement can be conflated. | Use separate draft/review/publish workflow, scheduled release time, test start/close window, and entitlement validity. The server decides availability. A later schedule edit cannot mutate historical attempts. |
| D-17 | Test-taking limits can be unclear or bypassed if enforced only in the UI. | Declare attempt count, eligibility, cooldown, start/close, retake, result release and quota semantics before sale; enforce atomically on the server and test retry/concurrency cases. |
| D-18 | Subject packages and a multi-subject Mega Bundle could be treated as inseparable or mutate purchased contents/access. | Make each subject package an independently sellable P0 product. The optional flat Mega Bundle is an additional one-level discounted offer; snapshot price/composition at order time and preserve grant provenance and explicit per-child validity. Nested bundles remain P2. |
| D-19 | Upsell, learner contact capture and in-app marketing may become deceptive or privacy-invasive. | Use clear optional offers and affirmative purchase action; collect minimum contact data for stated purposes; separate channel-specific marketing preferences, opt-out, frequency controls and audit. Check Play policy for Android placements. |
| D-20 | Affiliate incentives and cross-affiliate dashboards can expose personal/commercial data or reward spam. | Approval-based programme, own-account visibility, refund-aware verified commission, limited anonymised benchmarks, quality/compliance eligibility and manager/owner reporting. |
| D-13 | Daily free-test “one per day” lacks timezone/reset semantics. | Store academy timezone; enforce server-side atomic quota using a declared calendar-day boundary. |
| D-14 | Attempt/content mutation and historical scoring are not fully aligned. | Freeze question/scoring/template versions at attempt start; corrections create an auditable amended result process rather than mutating history. |

---

## 7. Recommended domain model additions

Keep the existing entity inventory but ensure the canonical schema includes at least these concepts.

| Domain | Required concepts |
|---|---|
| Academy / tenancy | Academy, domain/brand, settings, tenant scope (only if SaaS decision requires it) |
| Identity | User, LearnerProfile, StaffRole, Permission, RoleAssignment, Scope |
| Content | Subject, Topic, Exam, SyllabusVersion, Question, QuestionVersion, QuestionTranslation, QuestionAsset, QuestionReview, EducationalContentDocument, QuestionContentBlock, MathExpressionSource, VisualSpec, VisualAsset, RenderJob, MathRenderCache |
| Assessment | ExamTemplate, TestBlueprint, Test, TestVersion, Section, TestQuestion, Attempt, AttemptAnswer, AttemptEvent, Evaluation, ResultSnapshot |
| Commerce | Product, ProductVariant/Plan, Price, Bundle, BundleCompositionSnapshot, Coupon, CouponRule, CouponRedemption, Offer/Recommendation, Order, OrderLineSnapshot, Payment, Refund, PaymentEvent |
| Content release | ContentReleaseSchedule, ReleaseGroup, AvailabilityWindow, ReleaseEvent |
| Attempt policy | AttemptPolicy, AttemptQuota/Counter, Cooldown, AttemptEligibilityDecision |
| Identity/governance | StaffInvitation, RoleTemplate, Permission, RoleAssignment, ResourceScope, AffiliateAccount, AffiliateApplication, ReferralCode/Link |
| Marketing | ContactPoint, PurposeNotice, ChannelPreference/ConsentRecord, SuppressionEntry, Campaign, CampaignDelivery, UnsubscribeEvent |
| Affiliate finance | AttributionEvent, CommissionRuleVersion, CommissionLedgerEntry, CommissionHold/Reversal, PayoutBatch, PayoutRecord |
| Access | EntitlementGrant, GrantSource, ResourceAccessDecision, Revocation |
| Revision | Bookmark, BookmarkNote, MasteryState, RevisionSession |
| Content authoring | QuestionEditorDraft, QuestionRevision, QuestionApproval, QuestionUsageReference |
| Import pipeline | ImportJob, ImportSourceArtifact, ImportFieldMapping, ImportRow, ImportIssue, SanitisationEvent, ImportCommit, ImportRowError |
| Operations | AuditEvent, SecurityEvent, Notification, SupportTicket, ExportJob |
| Integrations | ProviderAccount, WebhookEvent, ExternalIdentity, IntegrationCredentialReference |

**Product/package invariant:** a subject package is independently purchasable as a Product even when it is also a component of a flat Mega Bundle. Each order records the exact product/package version, price and included-content snapshot. A direct subject purchase and a Mega Bundle grant remain separate grant sources; expiry/revocation of one does not silently erase the other.

**Important invariants**
- A published test version is immutable to active attempts.
- Each submitted attempt points to exact test/question/scoring versions.
- Answer persistence is idempotent and acknowledged.
- Payment webhooks are idempotent and reconcile to one order/payment state.
- Every content read returns a server-computed entitlement decision.
- Each privileged action is authorized for actor + resource + scope.
- Staff cannot self-assign elevated permissions; owner-controlled grants/revocations and approvals are audited.
- Affiliates can access only their own referral and payout records; learner PII and assessment data are not exposed to them.
- Scheduled release, test window, attempt limit and entitlement are separate server-side decisions.
- Bundle composition and price are snapshotted against the order; later catalogue changes do not rewrite existing grants or orders.
- A commission is provisional until policy-defined eligibility/return windows expire; refunds, chargebacks and cancellations create traceable reversals rather than destructive edits.
- Promotional contact permission is channel- and purpose-specific where required, revocable, checked before dispatch and separate from service-message eligibility.
- Historical results never silently change when content is edited.
- Each source file import has a traceable job, immutable original source/hash, template/parser version, field mappings, row outcomes and actor.
- External LLMs are untrusted file authors only; all content enters through the same operator-authorised import, validation, review and commit pipeline.
- Mathematical source is preserved exactly in the immutable question version; renderer output is derived/cacheable data and cannot replace the authored expression.
- An equation parse pass proves syntax acceptance only, never semantic correctness or the correctness of the question's answer key.
- External LLM markup is converted to a KVR content tree; it is never directly injected as HTML or app markup.
- Every visual object is a versioned typed payload rendered only by an approved adapter; arbitrary Python/JavaScript/HTML/CSS and external-resource loads are prohibited.
- A generated visual asset is derived from a preserved source specification and is cached against its renderer/configuration/font identity.
- Sanitised working content never overwrites the original upload; deterministic transformations and manual edits are traceable.
- No question is committed from an import while a blocking validation error remains; warnings require explicit authorised acceptance.
- Import retries and commit retries are idempotent; partial failures can resume without duplicate records.
- Question-level AnswerTimeSeconds is a hint only; TestDurationSeconds is owned by the exam/test configuration and controls the actual timer.

---

## 8. Non-functional acceptance requirements

These are release gates, not optional polish.

### Content import and authoring integrity
- Test supported XLSX/CSV templates with missing/extra/duplicate headers, blank rows, malformed records, invalid question types, invalid answer keys, missing choices, duplicate questions, invalid marks, invalid taxonomy references and mixed-language content.
- Verify safe sanitisation with script/event-handler markup, unsafe links, formula cells, embedded media, unsupported formatting and malicious or malformed files. Confirm that Telugu combining marks, ZWJ/ZWNJ, equations and supported formatting remain correct in the preview.
- Verify time parsing with valid seconds and MM:SS values, zero/negative/out-of-range values, ambiguous strings and Excel serial values. Prove question AnswerTimeSeconds never silently changes TestDurationSeconds.
- Verify the manual editor, row exclusion, safe bulk metadata edits, error/warning counters, warning acceptance audit, re-verification, preview and idempotent commit/retry.
- Verify external LLM file hand-off with no direct app/API/database access; parse supported KVR markup and typed visuals; reject forbidden HTML/CSS/JS/Python; render representative Biology, Physics, Geography, History and Polity fixtures when those subjects are in the approved launch content; test charts, map/CRS integrity, biology labels, physics units/vectors, historical date precision, polity as-of dates, timelines, process/tree diagrams and reasoning patterns. Test bounded visual workers, source/output hashes, mobile reflow, web/Android parity and accessible captions. Also validate inline/block TeX, MathML/screen-reader behavior, Telugu text around formulas and question-version integrity. A human independently checks mathematical correctness, diagrams, geographic boundaries, chronology, legal/institutional claims, data scales and answer keys.
- Verify that correcting a published/used question creates a new version and preserves historical test/attempt snapshots.

### Reliability and performance
- Establish expected concurrent candidates, peak attempts and result-generation load before choosing infrastructure.
- Load test at the agreed peak plus safety margin; test autosave, countdown, submission and result processing under concurrency.
- Use server time as the clock source; document client drift and reconnection behavior.
- Test retry, duplicate requests, tab close, refresh, short network loss, long network loss and simultaneous sessions.
- Define measurable uptime, response-time and recovery targets with the owner.

### Security
- Threat-model exam attempts, answer-key access, coupon abuse, payment callbacks, privilege escalation, learner exports and tenant boundary (if relevant).
- Protect answer keys and paid explanations server-side.
- Rate-limit login, attempts where applicable, OTP, bookmark, coupon and export actions.
- Test authorization on every sensitive API, including direct object references.
- Audit staff changes and exports; redact secrets and limit sensitive log retention.

### Accessibility and localization
- Keyboard-only exam completion for the supported core question types.
- Screen-reader labels and focus feedback for question palette and status changes.
- Text zoom, contrast, responsive layout and readable formulas.
- Test real Telugu/English font shaping if those languages are enabled; codepoint support alone is insufficient.
- Learner language switch must preserve the active attempt and selected answers.

### Data integrity and recovery
- Backup and restore exercise must be demonstrated.
- Restore must preserve order, entitlement, attempts, answer versions, result snapshots and audit evidence.
- Every migration must have rehearsal, reconciliation and explicit owner approval.
- Data deletion/anonymization must respect legal retention requirements and audit needs.

---

## 9. Metrics that prove the product works

Do not invent target percentages until the owner has a baseline. Measure the following from launch:

| Outcome | Metric |
|---|---|
| Acquisition | Product-page view → registration; free product enrolments by source |
| Activation | New learner → first completed test; time to first attempt |
| Exam reliability | Answer-save failure rate; duplicate submit rate; attempts interrupted/resumed; auto-submit correctness |
| Learning value | Repeat test rate; improvement between first/latest attempts; topic weakness coverage; bookmark-to-review rate |
| Product quality | Question import error rate; duplicate question rate; flagged answer-key correction rate |
| Conversion | Free-to-paid conversion; time from first free attempt to purchase; checkout/payment failure and refund rates |
| Retention | Weekly active test takers; series completion; returning learner rate; renewal only after subscriptions launch |
| Content quality | Question-level wrong/skip/time distribution; test-level completion and section timing |
| Operations | Support first-response time; unresolved ticket age; payment reconciliation exceptions |
| Governance | Unauthorised access tests; unlogged privileged actions; export audit completeness; privacy request turnaround |
| Cost | Cost per active candidate, test attempt, notification and payment transaction |

Use cohort definitions that do not change retroactively. Segment metrics by exam/product/version and distinguish first attempt from repeat attempts.

---

## 10. Delivery sequence and approval gates

### Gate 0 — Product and commercial decision
- Confirm target buyer and first exam streams; the operating model is already one owner-operated KVR Studies academy, not SaaS.
- Confirm first 1–3 target exams, their question types, languages, marking rules and candidate UX.
- Validate payment gateway, product catalogue, refund policy and commercial packaging.
- Approve P0/P1/P2 priority and non-goals.

### Gate 1 — Canonical contracts and domain
- Freeze question, question-version, exam-template, test-version, attempt, result, product, order, payment and entitlement contracts.
- Decide tenancy before auth/data schema freeze.
- Publish role/permission matrix, sub-admin lifecycle and approval boundaries, affiliate data boundary, and privacy/contact-purpose inventory.
- Define release schedule, attempt/retake limits, bundle validity and the order-time product snapshot semantics.

### Gate 2 — Content and exam engine
- Import and validate representative question sets.
- Prove test blueprint and published-version behavior.
- Complete exam-player fault injection and reproducible scoring.

### Gate 3 — Commerce and learner retention
- End-to-end free enrolment and paid purchase.
- Idempotent payment callback and reconciliation.
- For any enabled promotion: test clear offer terms, explicit add-on consent, channel preference/opt-out, audience suppression and Android payment-policy restrictions.
- For any enabled affiliate flow: test approval, referral attribution, refund reversal, own-account-only visibility and payout audit.
- Entitlement checks on test, solution, PDF and bookmark surfaces.
- Result insights and revision loop.

### Gate 4 — Operations and security
- RBAC and audit tests.
- Load, backup/restore, privacy/export and accessibility evidence.
- Owner/content/commerce/support dashboards.

### Gate 5 — Release readiness
- Product owner accepts the end-to-end acceptance matrix.
- Independent review of critical exam/payment/security changes.
- Release artifact, operational runbook and rollback/forward recovery approved.

---

## 11. Explicit non-goals for the first release

Unless the owner changes the business model or buyer evidence, do not include:
- Full video-course LMS and content community.
- Live-class delivery, webinar platform or attendance system.
- Native iOS app. The Android learner application remains part of the owner-directed KVR Studies product, subject to the distribution and payments release gate.
- SCORM/LTI and enterprise learning interoperability.
- AI tutor, auto-generated study plans or automatically published AI questions.
- Full adaptive testing and psychometrics.
- Public all-India ranking.
- Full warehouse/logistics management.
- Nested Mega Bundles and complex discount optimisation.
- Multi-academy self-service SaaS, unless this is the actual product to be sold.
- Advanced enterprise identity provisioning before a customer requires it.

---

## 12. Final recommendation

**Approve the exam-first P0 baseline, not the entire accumulated wishlist.** The first release should make one learner journey exceptionally dependable: discover a relevant test product, register, access it, complete an authentic timed assessment, receive a trustworthy report, revise errors and purchase the next suitable product. In parallel, the owner must be able to create/validate questions, publish series, reconcile payments, enforce roles and diagnose content/learner issues.

Competitor research says the market baseline includes academy websites, course sales, apps, content protection, question banks, quizzes/tests, reporting and marketing. ELMS should match the relevant exam-preparation baseline and then differentiate with stronger exam-session reliability, versioned content, explainable analytics, revision and operational governance. Do not spend the first release building broad course features that are not essential to the target exam journey.

The single-academy operating model is resolved. The remaining bounded owner decisions before implementation-contract freeze are:
1. Which one to three exam streams, question formats, language versions and exam-specific regulations form the first saleable catalogue?
2. Which product prices, validity periods, attempt/retake limits and refund terms will apply to each launch offer?
3. Which payment gateway and authentication approach will be selected after repository/operational evaluation?
4. Will Android launch as consumption-only, or will the owner elect to meet all requirements of an available Google Play billing/alternative-billing programme?
5. When the affiliate programme is introduced, what commission basis, attribution window, hold period, payout threshold and eligible products will the owner approve?

These decisions are intentionally bounded. The document is now a coherent product recommendation, but remains a proposed baseline until the owner approves it; this PR does not itself authorise implementation, spend, production release or merge.

---

## Repository skills used

The following repository skills were read from this checkout and applied to the documentation review and product-contract changes:

| Skill | Application |
|---|---|
| `.agents/skills/agent-runtime-discovery` | Confirmed the available GitHub connector and repository access; distinguished repository skill files from actual host runtime loading. |
| `.agents/skills/agentic-engineering-orchestrator` | Selected a bounded, documentation-only product/specification workflow and human approval gates. |
| `.agents/skills/repository-discovery` | Inspected repository instructions, PR refs, source file, MVP 0 authority document, companion research and skills. |
| `.agents/skills/product-discovery` | Converted the owner's four marked ideas into user/operational outcomes, staged value and non-goals. |
| `.agents/skills/research-source-verification` | Checked official Python renderer, domain-library, release, licence, map-data and OSM tile-policy sources; distinguished renderer vs data-processing packages and their as-of dates. |
| `.agents/skills/specification-contracts` | Defined release/attempt contracts, external-LLM file hand-off, KVR semantic markup, typed visuals, renderer outputs and acceptance conditions. |
| `.agents/skills/domain-modeling` | Added release/attempt concepts, source TeX, structured content nodes, visual specifications/assets, render jobs and derived render-cache ownership. |
| `.agents/skills/architecture-decisions` | Kept one shared single-academy model and separate server-authoritative boundaries; avoided imposing a new technology stack. |
| `.agents/skills/security-privacy-review` | Applied least privilege, external-LLM/TeX/visual-payload trust boundaries, bounded render workers, no arbitrary code execution, safe output and dependency/license review. |
| `.agents/skills/data-migration-safety` | Defined source-preserving import jobs, typed staging, idempotent commit/retry, reconciliation and recovery evidence. |
| `.agents/skills/accessibility-localization` | Added semantic colour roles, text alternatives, contrast, Telugu/MathML/screen-reader/TalkBack, zoom/reflow and web/Android parity evidence requirements. |
| `.agents/skills/simplify-change` | Staged complex Mega Bundles, predictive campaigns and affiliate automation after the basic revenue/entitlement system is reliable. |
| `.agents/skills/documentation-maintenance` | Updated proposal and MVP scope to cover Biology, Physics, Geography, History and Polity visuals while keeping specialist packages staged. |
| `.agents/skills/change-request-workflow` | Updated the file on the existing PR head branch only; left the PR target and main untouched. |
| `.agents/skills/source-control-governance` | Preserved the branch/PR boundary; no branch protection or administrative policy changes were attempted. |
| `.agents/skills/code-review` | Reviewed the complete before/after requirements context, authority conflicts, permissions, privacy and payment edge cases. |
| `.agents/skills/verification-loop` | Checked document links/anchors, TeX delimiters, import invariants, issue codes and PR state; recorded that application builds, runtime equation rendering and assistive-technology tests remain unrun. |

**External verification sources:** [Google Play Payments policy](https://support.google.com/googleplay/android-developer/answer/9858738?hl=en-IN), [Google Play India alternative billing programme](https://support.google.com/googleplay/android-developer/answer/13306652?hl=en), [Digital Personal Data Protection Rules, 2025 — Gazette](https://egazette.gov.in/WriteReadData/2025/267650.pdf), and [TRAI advice to commercial senders](https://www.trai.gov.in/advice-to-senders/). These are product-planning controls, not legal advice or a certification of compliance. Google Play requirements and channel rules must be rechecked at Android release time.

**Verification limitation:** These are documentation-only changes made through the GitHub contents API. No application build, KaTeX/Matplotlib/GeoPandas/Cartopy/Biopython/Manim/RDKit/PyVista integration, visual-rendering parity test, map-data audit, screen-reader/TalkBack test, Oracle service provisioning, cost benchmark, automated legal compliance test or end-to-end campaign/payment test was run or claimed.

---

## Research method and evidence rules

- Research snapshot: 27 December 2026.
- Primary sources prioritised: official product pages, pricing pages and official help/support documentation.
- Competitors selected for relevance, not claimed market-share ranking: Learnyst (direct), Graphy (creator commerce), Classplus (Indian coaching institute operations) and Teachmint (institutional assessment).
- Product-page statements are vendor descriptions, not independent proof of quality or performance.
- Pricing is dynamic, taxes/gateway fees/transaction shares may apply, and regional pages disagree. Obtain a written quotation before comparing total cost.
- See the companion source register for URLs, observed capabilities, discrepancies and limitations.
