# KVR Studies (ELMS Project) — Product Overall Features: Research-Backed Product Proposal

**Document:** Proposed product-level feature baseline  
**Version:** 1.0  
**Research snapshot:** 27 December 2026  
**Status:** Proposed — requires product-owner approval before it becomes the implementation contract  
**Authority input:** [IDEATION/MVP 01 Full Scope Definition.md](../MVP%2001%20Full%20Scope%20Definition.md) — LMS Grade App, MVP 01 Final Scope Definition v3.0  
**Companion:** [Competitor Feature Matrix and Source Register](./COMPETITOR_FEATURE_MATRIX_AND_SOURCE_REGISTER_v1.0.md)

**Customer-facing brand and immediate release authority:** KVR Studies is the customer-facing brand; ELMS remains the engineering repository codename. The [KVR Studies Product Owner Direction and MVP 0 Scope](./KVR_STUDIES_PRODUCT_OWNER_DIRECTION_AND_MVP0_SCOPE_v1.0.md) resolves the operating model as one owner-operated academy and defines the immediate first-revenue release. Where this v1.0 research proposal conflicts with that MVP 0 addendum, the addendum governs immediate scope.

---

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
Discovers a free or paid exam product; registers; selects preferred language; starts a practice or scheduled attempt; saves and resumes safely; submits; receives a transparent result; studies explanations; reviews weak topics; bookmarks questions; and purchases relevant next practice.

### Content Admin / Question Editor ((CONTENT DRIPPING - IT MEANS WITHOUT UPLOADING REAL EXAMS IN ONE DAY JUST CREATING EXAMS AND PUT INTO BUNDLES LOCKING FOR WHILE TO DO TIME MANAGEMENT - HOPE YOU GOT MY POINT..)) ((ADDING INDIVUDUAL SUBJECT WISE PACKS/BUNDLES INTO ONE MEGA BUNDLE AND SET DISCOUNT PRICE)) ((TEST TAKING LIMITING CONTROLS))
Imports, creates, tags, validates, translates, reviews and versions questions; assembles tests; previews candidate experience; schedules and publishes content; examines defective items and question usage.

### Commerce Admin ((IMPLIMENT ALL ADVANCED SELLING METHODS I HAVE ONE EXAMPLE UPSELLING)) ((LEARNER DATA COLLECTION WHATSAPP MOBILE NO, EMAIL FOR LATER MARKETING TARGETS....)) ((IN APP MARKETINGS...))
Creates products and pricing plans; configures payment methods, coupons and bundles; reviews orders, refunds and payment reconciliation; inspects entitlement failures and sales reports.

### Support Agent
Finds a learner and their order/attempt history within a limited scope; views the support issue; performs specifically permitted support actions; and records what was changed.

### Owner / Super Admin ((SUB ADMIN CREATION WITH ASSIGNING ROLES))
Sees operational decisions: sales, learner activation, test health, content quality, cohort outcomes, support backlog, privacy/export events, staff activity and platform reliability.

### Affiliate ((MOSTLY YOUTUBERS, WHATSAPP GROUP ADMINS, TELEGRAM GROUP ADMINS, SOCIAL MEDIA INFUENCERS, COUPON CODE GENERATION AND ASKING FOR APROVALS, MAY BE ITS BETTER TO IMPLIMENTING ANY PROOVEN METHOD TO ENCOURAGE THEM TO STANDOUT WITH US IN LONGTERM BY SHOWING OTHER AFFLIATE EARNINGS, SETTING DAILY ACTIVITES, GOALS, IN SOCIAL MEDIA BRAND PROMOTION TO INCREASE THEIR REVENUE PERCENTILE BY REWARD SYSTEMS DESIGN INDEPTH STRATAGIES, TRACKING SYSTEM WITH IN OWN ADMIN, SUBADMIN, OWNER DASHBOARDS))
Sees only their assigned referral link/code, attributed sales, approved commission, reversal/hold state and payout history.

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
- Question body, instructions, options/answer, explanation/solution, marks, negative marks, media, mathematical notation and accessibility text.
- Reuse references: tests reference question versions; they do not silently copy mutable content.
- Immutable question-version snapshots for published attempts and historic reports.
- Content states: Draft → Needs Review → Approved → Published/Reusable → Retired. A question must not enter a live test without required validation/review.
- Duplicate detection with human choices: skip, merge, replace by new version or allow duplicate with reason.
- Import from Excel and CSV using a published schema; upload, parse, validate, preview, row-level errors, duplicate review, explicit commit and import report.
- Bulk export of questions with answer, explanation, marks, difficulty, tags, question type and source metadata.
- Usage list and basic question health: tests using the question, attempts, correct/wrong/skip rate and last use.
- Grouped questions for passages/shared stimulus/instructions where a target exam requires it.
- Source/rights field and author/reviewer attribution for defensible content provenance.

**P1**
- DOCX/Word importer with robust preview and explicit human correction. Add PDF extraction only after testing representative real files.
- AI-assisted draft extraction/normalisation from poor source material. AI output remains Draft and cannot be auto-approved or published.
- Translation workflow with separate language versions, reviewer and alignment to the same canonical concept/question version.
- Question-level review comments, approval queue and question change impact report.
- Rich item analysis, discrimination/difficulty indicators where statistically meaningful.

**P2**
- OCR for scanned books and exam papers at scale; automated content generation; large-scale external question sourcing; question marketplace.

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
- Sellable products: single mock test, test series, PDF/eBook, free product and basic flat bundle.
- One-time purchase and free enrolment.
- Product preview and locked-content description.
- Pricing plan lifecycle: Draft → Publish → Lock; clone to change a published price.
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
- Flat bundles plus selected coupon stacking; private campaign codes; bulk code generation.
- Affiliate link/code tracking with refund-aware commission calculation and payout ledger.
- Auto-applied offers, abandoned checkout recovery and behavioural upgrade paths.
- Print add-on order capture and a third-party fulfilment adapter if demand is validated.

**P2**
- Nested Mega Bundles, sophisticated promo optimiser, global pricing/multi-currency and full marketplace commissions.
- Warehouse, stock management and complex returns are out of scope unless physical products become a core business.

**Entitlement rule clarification:** grants from different independent sources should be OR-composed: any valid active grant can provide access. Within a single bundle grant, the child product's access is capped by the bundle validity and the product's own restrictions (the effective expiry is the earlier applicable expiry). A later direct purchase must not be accidentally shortened by an unrelated bundle's expiry.

### 4.9 Learner management and staff operations

**P0**
- Learner search and filters by contact, date, product, status, last active, purchase and attempt.
- Single learner profile with orders, entitlements, attempts, results, bookmarks, consent/privacy state and support cases.
- CSV export with role-based permission, filters reflected in export, export history, actor, timestamp, record count and expiring download link.
- Bulk learner import with duplicate handling and import report.
- Group creation from filtered lists.
- RBAC with named role templates and permission-level overrides.
- Scope restrictions by assigned products/cohorts/groups where those concepts exist.
- Before/after audit log for privileged actions; actor, timestamp, source, entity, reason and immutable event reference.

**P1**
- Custom learner fields with field-level privacy settings.
- Scheduled reports and carefully scoped data export API.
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
- Orders, payment exceptions, refunds, coupon redemption, pricing plans and affiliate commissions only if affiliate function is enabled.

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
- In-app support request with ticket ID, category, status, assignee, history and secure attachment handling.
- Shared email support workflow and visible response expectations.

**P1**
- Browser push/FCM integration, learner segments and campaign scheduler.
- Manual WhatsApp Business contact support; do not assume WhatsApp API delivery is free.
- Telegram opt-in bot for daily practice or reminders.
- WhatsApp Business Platform automation only after message pricing, consent, template categories, 24-hour service window and operating policy are verified.

**P2**
- Full external helpdesk synchronisation and AI support agent. Human escalation remains available.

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

**Immediate-scope precedence:** The P0/P1/P2 catalogue in this research proposal is the broad strategic recommendation, not a commitment to ship every P0 item before revenue. The owner-directed [MVP 0 scope](./KVR_STUDIES_PRODUCT_OWNER_DIRECTION_AND_MVP0_SCOPE_v1.0.md) is the controlling first-revenue scope. For MVP 0, Android learner access is included; enterprise SSO, multi-academy SaaS, complex subscriptions, mega-bundles, affiliate operations and print fulfilment are deferred unless the owner explicitly changes the plan.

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
- Subscription/autopay, improved coupon stacking, affiliates and advanced offers.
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

## 6. Required corrections and decisions against MVP v3.0

These issues must be resolved before converting this proposal into a final implementation specification.

| ID | Current scope issue | Recommendation |
|---|---|---|
| D-01 | Section 16 says SSO is out of scope while Sections 21 and 24 call SAML/OIDC SSO P0. | Split consumer login (OIDC/social login) from institutional SAML SSO. Keep enterprise SAML/SCIM P1/P2 unless a signed buyer requirement makes it P0. |
| D-02 | Nested Mega Bundle and complex flattened entitlement logic are P0. | Launch with flat bundles; move nested bundles to P1/P2 after basic entitlement and expiry rules are proven. |
| D-03 | Print fulfilment integration is P0 but warehouse/logistics is out of scope. | Make print product/order capture P1 only after demand and a reliable fulfilment partner are verified. No inventory/warehouse in MVP. |
| D-04 | Subscription autopay is P0. | Launch one-time payment/free enrolment first unless UPI Autopay is a validated commercial requirement. Preserve plan/grant abstractions for later. |
| D-05 | Consent is shown as required for every data category. | Replace with purpose/data inventory, appropriate lawful basis, specific notices/choices and counsel-reviewed handling. A single blanket consent cannot solve every legal purpose. |
| D-06 | Bundle validity language uses an “intersection” in a way that may accidentally cap independent purchase grants. | OR across independent valid grants; apply the earliest applicable expiry only within one bundle grant chain. |
| D-07 | NTA-style behavior may be assumed across all exams. | Make exam template the rule source. NTA mode is one template, not a universal fixed behavior. |
| D-08 | Rank/percentile can mislead for small cohorts. | Gate with minimum cohort size, identify the comparison group, protect learner identity and make public ranking opt-in. |
| D-09 | DRM/screenshot controls can be read as absolute prevention. | Describe as deterrence, access restriction and evidence; do not promise impossible total anti-capture protection. |
| D-10 | Import scope is broad (XLSX/CSV/DOCX/TXT and AI) for first launch. | P0 Excel/CSV with excellent preview/validation; DOCX and AI parsing later. |
| D-11 | Data model table is only a delta from v1.0 and may be read as a full canonical schema. | Maintain one consolidated canonical entity/data dictionary before schema freeze. |
| D-12 | Tenant/business model not explicit. | Decide academy-first vs SaaS tenancy before authorization and data contracts freeze. |
| D-13 | Daily free-test “one per day” lacks timezone/reset semantics. | Store academy timezone; enforce server-side atomic quota using a declared calendar-day boundary. |
| D-14 | Attempt/content mutation and historical scoring are not fully aligned. | Freeze question/scoring/template versions at attempt start; corrections create an auditable amended result process rather than mutating history. |

---

## 7. Recommended domain model additions

Keep the existing entity inventory but ensure the canonical schema includes at least these concepts.

| Domain | Required concepts |
|---|---|
| Academy / tenancy | Academy, domain/brand, settings, tenant scope (only if SaaS decision requires it) |
| Identity | User, LearnerProfile, StaffRole, Permission, RoleAssignment, Scope |
| Content | Subject, Topic, Exam, SyllabusVersion, Question, QuestionVersion, QuestionTranslation, QuestionAsset, QuestionReview |
| Assessment | ExamTemplate, TestBlueprint, Test, TestVersion, Section, TestQuestion, Attempt, AttemptAnswer, AttemptEvent, Evaluation, ResultSnapshot |
| Commerce | Product, ProductVariant/Plan, Price, Bundle, Coupon, CouponRule, CouponRedemption, Order, Payment, Refund, PaymentEvent |
| Access | EntitlementGrant, GrantSource, ResourceAccessDecision, Revocation |
| Revision | Bookmark, BookmarkNote, MasteryState, RevisionSession |
| Operations | ImportJob, ImportRowError, AuditEvent, SecurityEvent, Notification, SupportTicket, ExportJob |
| Integrations | ProviderAccount, WebhookEvent, ExternalIdentity, IntegrationCredentialReference |

**Important invariants**
- A published test version is immutable to active attempts.
- Each submitted attempt points to exact test/question/scoring versions.
- Answer persistence is idempotent and acknowledged.
- Payment webhooks are idempotent and reconcile to one order/payment state.
- Every content read returns a server-computed entitlement decision.
- Each privileged action is authorized for actor + resource + scope.
- Historical results never silently change when content is edited.
- Each source file import has a traceable job, source, row outcomes and actor.

---

## 8. Non-functional acceptance requirements

These are release gates, not optional polish.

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
- Confirm target buyer and business model: one ELMS academy or multi-academy SaaS.
- Confirm first 1–3 target exams, their question types, languages, marking rules and candidate UX.
- Validate payment gateway, product catalogue, refund policy and commercial packaging.
- Approve P0/P1/P2 priority and non-goals.

### Gate 1 — Canonical contracts and domain
- Freeze question, question-version, exam-template, test-version, attempt, result, product, order, payment and entitlement contracts.
- Decide tenancy before auth/data schema freeze.
- Publish role/permission matrix and privacy data inventory.

### Gate 2 — Content and exam engine
- Import and validate representative question sets.
- Prove test blueprint and published-version behavior.
- Complete exam-player fault injection and reproducible scoring.

### Gate 3 — Commerce and learner retention
- End-to-end free enrolment and paid purchase.
- Idempotent payment callback and reconciliation.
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
- Native Android/iOS branded apps.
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

The two owner decisions that block a truly final implementation scope are:
1. Is ELMS initially a single academy platform, or a multi-academy SaaS product to compete directly with Learnyst?
2. Which first exams, question formats, languages and test regulations are the initial release contract?

Until those are answered, treat the P0 baseline as the recommended product direction and keep vendor integrations, subscription details and enterprise features behind explicit decision gates.

---

## Research method and evidence rules

- Research snapshot: 27 December 2026.
- Primary sources prioritised: official product pages, pricing pages and official help/support documentation.
- Competitors selected for relevance, not claimed market-share ranking: Learnyst (direct), Graphy (creator commerce), Classplus (Indian coaching institute operations) and Teachmint (institutional assessment).
- Product-page statements are vendor descriptions, not independent proof of quality or performance.
- Pricing is dynamic, taxes/gateway fees/transaction shares may apply, and regional pages disagree. Obtain a written quotation before comparing total cost.
- See the companion source register for URLs, observed capabilities, discrepancies and limitations.
