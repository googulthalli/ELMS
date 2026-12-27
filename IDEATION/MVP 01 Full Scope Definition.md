# **LMS Grade App — MVP 01 Final Scope Definition (v3.0)**

**Document status:** Final — adds Owner, Admin, and Sub-Admin Dashboards · Learner Data Lifecycle · Single Sign-On · Free and Low-Cost Support Channels

**Changes from v2.0:** Added Section 19 (Owner, Admin, and Sub-Admin Dashboards), Section 20 (Learner Data Collection, Management, Export, and DPDP Compliance), Section 21 (Single Sign-On), and Section 22 (Support System: WhatsApp, Telegram, and Self-Hosted Ticketing). Updated the Owner-Configurable Matrix and the Priority Matrix with the new items.

---

## **1\. Executive Summary**

MVP 01 is a **test-preparation commerce system**, not a standalone test engine. It must simultaneously:

1. **Create and deliver** NTA-compliant timed Mock Tests and structured Test Series.  
2. **Operate** through a role-based admin hierarchy covering content, commerce, and affiliate management.  
3. **Retain** learners via bookmarking, PDF study material, and a daily free test habit.  
4. **Monetize** through subscription, direct purchase, multi-test bundles, and a full coupon/discount engine — all enforced server-side.  
5. **Re-engage and upsell** through event-driven push notifications and in-app upgrade prompts tied to real learner behaviour.

The commercial reference is the Toprankers CLAT ladder: **Free Test Series (3 full-length mocks) → Basic at ₹1,799 one-time (45+ mocks) → Standard at ₹3,599 one-time (135+ mocks, video analysis, detailed explanations)** . MVP 01 must support every rung plus the operator-side machinery to run it without engineering involvement.

---

## **2\. Product Architecture and Module Map**

### **2.1 Sellable product entities**

| Entity | Sold directly | In bundle | In subscription | Notes |
| ----- | ----- | ----- | ----- | ----- |
| **Mock Test** | Yes | Yes | Yes | Single timed test |
| **Test Series** | Yes | Yes | Yes | Container: Series → Set → Test |
| **Bundle** | Yes | Nested in Mega Bundle | Optional | Multiple products at discount |
| **Mega Bundle** | Yes | — | Optional | All-access or near-all-access package |
| **PDF Study Notes / eBook** | Yes | Yes | Yes | Chapter-structured PDF product |
| **Subscription Plan** | Yes | Yes | — | Recurring catalogue access |
| **Daily Free Test** | Free | Yes (as entitlement) | Yes | Acquisition and habit product |
| **Print Book / Physical Material** | Yes (add-on) | Optional | Optional | Ordered and fulfilled via third-party logistics |

### **2.2 Cross-cutting systems**

| System | Function |
| ----- | ----- |
| **Question Bank / Pool** | Stores questions with subject, topic, difficulty, type, and reuse references |
| **Entitlement & Paywall Service** | Server-side grant check at moment of content open |
| **Notification Service** | Event-driven push with frequency caps and segmentation |
| **RBAC & Audit Service** | Role-based access control with before/after audit trail |
| **Coupon & Discount Engine** | Validation, stacking rules, and redemption tracking |

### **2.3 Core structural rule**

Test Series is modelled as **Series → Set → Test**. A flat list cannot separate full-length mocks from sectional and topic tests, and cannot package a 135-test product for navigation.

### **2.4 Admin, Sub-Admin, and Role-Based Access Control (New in v2.0)**

The platform must support a **least-privilege RBAC model** across at least four actor classes. Role violations must be persisted in the audit log before the request is rejected; every protected endpoint verifies the caller's role before execution.

**Roles and scope:**

| Role | Scope | Key permissions | Restrictions |
| ----- | ----- | ----- | ----- |
| **Super Admin** | Platform-wide | All CRUD, pricing plan publish, RBAC assignment, audit log view, refund approval | Cannot bypass audit logging |
| **Content Admin** | Question bank, Mock Tests, Test Series | Create/edit/publish questions and tests, manage sets, view content analytics | Cannot set prices, cannot create coupons, cannot view revenue |
| **Commerce Admin** | Pricing plans, coupons, bundles, orders, refunds | Create/publish pricing plans, create coupons, manage bundles, process refunds | Cannot edit questions or tests |
| **Affiliate / Coupon Account** | Assigned campaigns only | View affiliate dashboard, generate links, view commission reports | Cannot access platform admin, cannot edit products |
| **Support Agent** | Read-only across users and orders | View learner progress, reset attempts, resend notifications | Cannot edit content, prices, or coupons |

**Audit trail requirements.** The audit trail must record the **who, what, when, before/after values, and affected record** — a role change from Learner to Manager must show the old and new values, not just the event. The audit log itself must be restricted to Super Admin and must be tamper-evident. Activity logs (logins, page views) and audit trails (record and setting changes) are distinct datasets and must be stored separately.

**Affiliate management.** The Commerce Admin role must be able to create affiliate accounts, assign commission rates, track referrals, and view payout status from a centralised dashboard. Affiliates see only their own dashboard: commission rate, affiliate code, cookie period, sales summary, and payment history.

---

## **3\. Mock Test Module (NTA-Standardised)**

### **3.1 Candidate-side interface — NTA CBT alignment**

The exam interface must replicate the NTA Computer-Based Test (CBT) interaction model, because candidates preparing for NTA-conducted exams must experience the real navigation conventions.

**Question palette states.** The palette must display, at minimum, five distinct states using colour codes and symbols:

| State | Meaning |
| ----- | ----- |
| **Not Visited** | Question has not been opened in this attempt |
| **Not Answered** | Opened but no option selected |
| **Answered** | Option selected and saved |
| **Marked for Review (unanswered)** | Flagged but not answered — **not considered for evaluation** in NTA mode |
| **Answered & Marked for Review** | Answered and flagged — **considered for evaluation** in NTA mode |

**Navigation rules.**

* Clicking a question number in the palette navigates directly to that question; this action **does not save** the answer to the currently displayed question.  
* “Save & Next” saves the answer and advances; “Mark for Review & Next” saves, flags, and advances.  
* Sections are displayed on the top bar; clicking a section name navigates to it, and the current section is highlighted.  
* After “Save & Next” on the last question of a section, the candidate is automatically taken to the first question of the next section.  
* A section summary legend appears above the question palette in every section.

**Timer.** The countdown timer is server-set, displayed in the top-right corner; when it reaches zero, the examination ends automatically without requiring candidate submission.

**Language.** A language-switch control must be available from the profile area, changing question content for the entire paper without losing attempt state.

**P0 — Bookmark integration within NTA mode.** The persistent Bookmark action is **separate from “Mark for Review.”** Bookmarking a question during an NTA-mode attempt must not alter the question's evaluation status in the palette. The bookmark is a revision pointer; the mark-for-review is an attempt-scoped evaluation flag.

### **3.2 Admin-side — bulk import pipeline with validation controls (New in v2.0)**

Bulk import is the single highest-leverage admin feature: without it, a 135-test series cannot be produced economically. The pipeline must support **Word, Excel, and TXT templates** and handle images, formulas, and complex question types.

**Import pipeline stages:**

| Stage | Control | Behaviour |
| ----- | ----- | ----- |
| **1\. Upload** | File type and size validation | Accept `.xlsx`, `.csv`, `.docx`, `.txt`; reject unsupported formats with a clear error |
| **2\. Parse** | Structural extraction | Extract stem, options, answer, solution, subject, topic, difficulty, type |
| **3\. Validate** | Field-level validation | Flag missing required fields, invalid difficulty values, empty options, duplicate option labels |
| **4\. Preview** | Admin review before commit | Show parsed questions in a table with error badges; admin can fix inline or reject the batch |
| **5\. Duplicate detection** | Content comparison | Compare stem text; for MCQs, compare stem plus options; surface duplicates for admin decision (skip / overwrite / import anyway) |
| **6\. Commit** | Transactional write | Write only validated rows; log the import event with actor, timestamp, row count, and error count in the audit trail |
| **7\. Post-import report** | Summary | Imported count, skipped count, error count with row references |

**Sub-admin controls.** Content Admins can run imports; Commerce Admins and Support Agents cannot. The import log is part of the audit trail and is visible to Super Admin.

**P1 — AI-assisted import.** For degraded source documents, an AI parsing layer can split stems, options, answers, and solutions, clean invalid formatting, and normalise to the platform schema. This is P1, not a V1 blocker, but the import schema must not preclude it.

### **3.3 Other Mock Test requirements**

**P0 — Immediate score report.** Total score, correct, wrong, unanswered, accuracy, time spent. Solutions are **text-based and entitlement-gated** — solution depth is a monetization lever.

**P0 — Question pool with reuse references.** A test references pool questions; it does not copy them. Pool metadata: `subject_id`, `topic_id`, `subtopic_id`, `difficulty`, `question_type`.

**P0 — Attempt limits.** At minimum “unlimited” and “one attempt only.” Toprankers’ FAQ treats attempt limits as a candidate-facing rule parameter.

**P1 — Untimed practice mode.** No timer, answers and explanations revealed as the candidate proceeds. This is a strong free-tier acquisition feature.

---

## **4\. Test Series Module**

### **4.1 Structure and validity**

**P0 — Series → Set → Test.** A Set groups Full-Length Mocks, Sectional Tests, or Topic Tests. A Test is the timed quiz inside the Set.

**P0 — Validity by days or fixed date.** Both models must be supported. Toprankers’ market uses both “valid till Dec ’27” fixed-date campaigns and “90 days from purchase” campaigns.

**P0 — Grace period after expiry.** Configurable, default 7 days. During grace, content remains accessible; after grace, entitlement resolves to expired.

### **4.2 Pricing plans on a single product**

A Test Series may carry multiple plans. MVP 01 supports:

| Plan type | Priority | Use case |
| ----- | ----- | ----- |
| **Free plan** | P0 | Toprankers’ 3 free full-length mocks |
| **One-time purchase** | P0 | Direct purchase of a test series package |
| **Autopay subscription** | P0 | Recurring catalogue access |
| **Limited-time offer** | P1 | Launch or festival pricing |
| **Custom instalment** | P2 | High-value premium packages |

**Plan lifecycle.** Draft → Publish → Lock. After publishing, price, discount price, and trial duration are locked; changing price requires cloning the plan. This prevents accidental price changes on live products and preserves an audit trail.

### **4.3 Series-level score aggregation**

**P0 — List view.** All tests in the series with the candidate’s score, accuracy, and completion status in one view. Cross-test trend charts are P1.

---

## **5\. Question Bank and Question Pool**

### **5.1 Metadata requirements**

Every question carries: `subject_id`, `topic_id`, `subtopic_id` (recommended), `difficulty` (Easy/Medium/Hard), `question_type` (MCQ / essay-type). This metadata is the prerequisite for bookmark subject/topic filters, topic-wise analytics, and pool-level content quality reporting.

### **5.2 Reuse and versioning**

**P0 — Pool-to-test reference.** A test references pool questions; it does not copy them.

**P0 — Question snapshot for bookmarks and historical reports.** If a question is edited or deleted, historical attempts and bookmarks must not break. Retain a minimal snapshot or a “question no longer available” resolution path.

**P1 — Usage analytics.** How many times a question has been used, answered, and left unanswered.

---

## **6\. Question Bookmarking**

### **6.1 Two separate behaviours**

**P0 — Mark for Review (transient).** Attempt-scoped; dies with submission. Its evaluation effect depends on the test mode: in NTA mode, “Marked for Review” without an answer is not evaluated; “Answered & Marked for Review” is evaluated.

**P0 — Bookmark (persistent).** Survives the attempt; appears in a global My Bookmarks view.

**Design rule:** These are separate data entities. The attempt mark must never silently become a persistent bookmark. After submission, if a candidate marked a question and got it wrong or left it unanswered, the system **prompts** to bookmark — it does not auto-convert.

### **6.2 Bookmark metadata and behaviour**

**P0 — Auto-inherited subject, topic, difficulty.** Attached from the pool at bookmark creation; no manual tagging.

**P0 — One bookmark per user per question.** Database-level unique constraint on `(user_id, question_id)`. A second source appends a source reference; it does not create a duplicate row.

**P0 — Personal note.** Up to 500 characters.

**P0 — Status: Active / Mastered / Archived.** Mastered drops out of the default active list; archived is hidden.

### **6.3 My Bookmarks view**

**P0 — Global view** across all products.

**P0 — Subject filter with counts** (e.g., “Legal Reasoning (42)”).

**P0 — Topic filter within a subject**, with counts.

**P1 — Combined filters:** subject \+ topic \+ difficulty \+ source test \+ correctness.

**P1 — Retry selected bookmarks as a quiz.** Gated by the same entitlement as normal question delivery.

### **6.4 Owner-side bookmark controls**

**P0 — Product-level enable/disable** at platform, bundle, series, test, and quiz-bank levels. **Precedence rule:** the most specific level wins.

**P0 — Bookmark is a reference, not an entitlement.** Every endpoint returning a bookmarked stem or solution runs the same entitlement check as normal delivery.

**P0 — Content visibility after expiry.** Default: metadata and note remain visible; stem and solution lock behind the paywall.

**P0 — Question deletion safety.** Bookmark persists with a snapshot or “question no longer available” label; note preserved.

**P1 — Abnormality controls.** Rate-limit bookmark creation; detect bookmarking every question in a test within seconds.

### **6.5 Server-side enforcement rules**

| Rule | Requirement |
| ----- | ----- |
| R1 | Creation checks the most specific applicable product toggle |
| R2 | Opening runs the entitlement check for the question |
| R3 | Retry checks entitlement for every selected question |
| R4 | Quota checks are atomic |
| R5 | `(user_id, question_id)` uniqueness enforced at the database level |
| R6 | Entitlement derived from subscription/enrolment records, never from a client flag |

---

## **7\. PDF Study Notes and Material**

### **7.1 Product form**

**P0 — PDF as a sellable product.** Sellable standalone, in a bundle, and in a subscription catalogue. Chapter/section structure with each PDF as a lesson. Learnyst models this as an eBook: “Create an eBook to sell or share PDF study material, such as revision notes or solved papers, as a product of its own” with sections such as “Unit 1: Cell Biology” and one PDF per chapter.

**P0 — Free PDF as lead magnet.** A free PDF product can be shared on social media and via direct link, capturing the reader into the CRM as a lead. The lead-magnet pattern: a short form captures name and email, then delivers the file via a link, optionally with a marketing opt-in. The free PDF product must record **open count, download count, and source** so the owner can measure lead quality.

**P1 — Mixed media material.** Notes, solved papers, and formula sheets as separate PDF lessons inside one product.

### **7.2 Access control and protection**

**P0 — Encryption option.** DRM for paid material; no encryption for shareable free lead magnets.

**P0 — Server-side entitlement check before open.** The PDF is never a static public URL; the server returns a signed, short-lived URL or protected viewer link.

**P0 — Validity and expiry.** Same as test series: days from purchase or fixed date.

**P1 — Per-user watermark.** Email or user ID embedded in the PDF. A leaked copy identifies the reader.

**P1 — Download limits and viewer-only mode.** Allow / view-only / limited downloads with expiry.

### **7.3 Owner controls**

| Control | Options | MVP 01 default |
| ----- | ----- | ----- |
| Encryption | DRM / None | DRM for paid; None for free lead magnets |
| Download allowed | Yes / No / Limited | View-only for paid; download for free |
| Watermark | None / Logo / User email / User ID | User email for paid |
| Validity | Days / Fixed date | Same as product plan |
| Access check | Per open | Required |

---

## **8\. Paywall, Entitlements, and Server-Side Enforcement**

### **8.1 Core principle**

A paywall that exists only in the UI is not a paywall. The server decides who can open what, at the moment of open. The established LMS pattern is a three-layer check: **authentication → role/plan check → resource-level check** answering “does this user have a grant for this specific resource, and is it still active.” If the grant is missing or expired, the server returns an error and the frontend shows an upgrade prompt.

### **8.2 Entitlement grant model**

`user_id`, `product_id`, `grant_type` (purchase / free plan / subscription / trial / admin grant), `start_at`, `expire_at`, `status` (active / expired / revoked).

Access to any content resolves by checking whether an active grant exists for **any product that contains the content**. Entitlement is checked per question or per PDF at open time — never frozen at bookmark or purchase time.

### **8.3 Paywall surfaces**

| Surface | Free user | Paid user | Expired user |
| ----- | ----- | ----- | ----- |
| Mock Test attempt | Free tests only | Full access | Locked |
| Score report | Basic | Full | Basic or locked (owner-configurable) |
| Per-question solution | Locked or limited | Full | Locked |
| Test Series listing | Visible with lock icons | Open | Visible, locked |
| Bookmark create | Allowed if product toggle on | Allowed | Allowed; content may lock |
| Bookmark open | Metadata visible; content locked | Full | Metadata visible; content locked |
| PDF study notes | Sample or locked | Full | Locked |
| Retry from bookmarks | Locked | Full | Locked |
| Print book add-on | View only | Purchasable | View only |

### **8.4 The bookmark paywall rule**

**A bookmark is a pointer, not a licence.** Every endpoint returning a bookmarked question's stem or solution runs the same entitlement check as normal question delivery.

---

## **9\. Monetization: Subscription, Direct Purchase, Bundles, Coupons, and Print (Expanded in v2.0)**

### **9.1 Direct purchase**

**P0 — One-time purchase of a test series package.** Toprankers’ Basic at ₹1,799 and Standard at ₹3,599 are the reference points.

**P0 — One-time purchase of a PDF product** with its own validity.

**P0 — One-time purchase of a single Mock Test.**

### **9.2 Subscription**

**P0 — Recurring access to a catalogue.** Learnyst models this as Autopay: charging learners on a recurring monthly basis.

**P0 — At least two tiers.** Basic: test series access, basic analytics. Pro: all test series, PDF notes, full analytics, priority support.

**P1 — Pause, cancel, grace period.**

### **9.3 Multi-test bundles and the Mega Bundle**

**P0 — Standard bundle.** Combines multiple products at a price lower than buying separately. The candidate must see bundle contents, the sum of individual prices, and the bundle price. Keep one anchor: show the bundle next to the single product so the buyer compares two real prices.

**P0 — Bundle-level bookmark toggle is separate from product-level.** The bundle toggle does not automatically enable bookmarking on products inside the bundle. The owner configures both.

**P0 — Mega Bundle (New in v2.0).** A Mega Bundle is an all-access or near-all-access package — the “Best” tier in a good–better–best structure, containing 7+ products at a steep discount but the highest average order value. Architecture requirements:

* A Mega Bundle is itself a Bundle entity with `bundle_type = "mega"`.  
* It may contain other Bundles as children, in addition to individual products.  
* The entitlement resolver must flatten nested bundles and grant access to every leaf product.  
* Validity: the Mega Bundle carries an overall validity; child products may carry their own. The resolver uses the **intersection** of grants.  
* Pricing display must show the Mega Bundle price against the sum of individual prices, with the saving readable in one glance.

**P1 — Bundle validity intersection.** The entitlement resolver handles the case where bundle validity and product validity differ.

### **9.4 Pricing plan lifecycle**

Draft → Publish → Lock. After publishing, price, discount price, and trial duration are locked. To change price, clone the plan. Retire by unpublishing or archiving.

### **9.5 Coupon and discount engine (New in v2.0)**

**P0 — Coupon types.** Support at least: percentage discount, fixed-amount discount, fixed final price. Coupons may apply to one-time purchases, subscriptions, and payment plans.

**P0 — Stacking rules.** Each offer carries a `combinable` flag. If two eligible offers are both combinable, they stack sequentially and the engine applies them in the order that gives the learner the **best possible total discount**. If any eligible offer is non-combinable, only one offer applies — the engine automatically selects the one with the **biggest discount**. Cart-based discounts do not stack with each other; the customer receives one clear cart-level discount.

**P0 — Redemption limits and validity.** Each coupon has: code (case-sensitive), usage limit (total and per-user), validity start/end, applicable products, and applicable plan types.

**P0 — Coupon management RBAC.** Only Commerce Admin and Super Admin can create, edit, or deactivate coupons. Support Agents can view coupon status but cannot modify. Every coupon creation and modification is written to the audit trail.

**P1 — Bulk coupon generation.** Generate N unique codes for a campaign, each with the same rules, for distribution via affiliates or offline channels.

**P1 — Auto-applied offers.** A price reduction that appears directly on the product page without a code entry, distinct from a coupon-based offer.

### **9.6 Print book ordering (New in v2.0)**

Toprankers’ Premium tier includes printed material. MVP 01 must support physical material as an **add-on product**, without building warehouse logistics.

**P0 — Print product as a sellable add-on.** A print book is a product entity with: title, price, shipping cost rule, and fulfilment partner reference. It can be sold standalone, as a bundle add-on, or as a Premium-tier inclusion.

**P0 — Order capture and fulfilment handoff.** When a print product is purchased, the platform captures a shipping address and emits an order event to a third-party fulfilment/logistics integration. The platform does **not** manage inventory; it manages the order record and status.

**P1 — Order status tracking.** Statuses: `placed → processing → shipped → delivered → returned`. The candidate sees status in their order history.

**P1 — Print product in Mega Bundle.** A Mega Bundle may include a print book as a physical component; the entitlement resolver grants the digital components immediately and creates the print order on bundle purchase.

**Out of scope for MVP 01:** warehouse management, inventory forecasting, returns processing beyond status capture.

---

## **10\. Daily Free Test, Conversion Engine, and In-App Upsell**

### **10.1 Daily free test**

**P0 — Minimum viable question set.** 30–40 questions covering major skill domains; enough to generate skill-level data without demanding a two-hour commitment.

**P0 — One free test per day per user**, server-enforced.

**P0 — Configurable content.** Question count, time limit, subject coverage, pool vs. fixed set, solution visibility.

**P0 — Same basic score report as paid tests.** Score, accuracy, time, per-question correctness. If the free report is too thin, there is no upgrade reason.

**P0 — Contextual upgrade CTA on the result page.** The result page is the conversion moment. The CTA must name the specific product and the specific benefit, and should recommend the series matching the candidate's subject weakness, not a generic “Buy now.”

### **10.2 Free-to-paid ladder**

| Tier | Product | Price model | Access |
| ----- | ----- | ----- | ----- |
| Entry | Daily free test | Free | One per day, minimum question set |
| Trial | Free test series (e.g., 3 full-length mocks) | Free plan | Limited time or attempts |
| Low-priced entry | Basic test series | One-time purchase | Full series, basic analytics |
| Mid-tier | Standard test series | One-time purchase | Full series, detailed solutions, topic analysis |
| Premium | Premium series or subscription | One-time or autopay | All tests, PDF notes, print add-on |
| Bundle | Full package | One-time purchase | Multiple products at discount |
| Mega Bundle | All-access | One-time purchase | Nested bundles, near-all-access |

This mirrors Toprankers’ Free → Basic ₹1,799 → Standard ₹3,599 → Premium structure.

### **10.3 Conversion features**

**P0 — Contextual upgrade CTA** on every locked surface.

**P0 — Locked content preview.** A locked test shows the first test or first 5 questions; a locked PDF shows a sample page.

**P0 — Free plan on a paid product.** A product can carry both a Free plan and a paid plan.

**P1 — Coupon and limited-time offer** with a visible deadline.

### **10.4 In-app upgrade prompts and popup system (New in v2.0)**

A popup is a **trigger**, not a wall. The paywall CRO discipline applies: value before ask, show don't just tell, friction-free path, and respect the no.

**Trigger types and rules:**

| Trigger | When it fires | Frequency cap | Dismissal |
| ----- | ----- | ----- | ----- |
| **Feature gate** | User clicks a paid-only feature | Every occurrence, with a clear explanation | Easy continue-free option |
| **Usage limit** | User hits a free-tier limit (e.g., daily test done, bookmark quota) | Once per limit event | Show what upgrading provides |
| **Trial expiration** | 7 days, 3 days, and 1 day before expiry | Three warnings total | Summarise value received |
| **Time-based** | After X days or sessions of free use | Maximum once per 7 days | Subtle banner or modal; easy dismiss |
| **Context-triggered** | Power user behaviour (streak ≥ 7 days, high usage) | Maximum once per campaign | Contextual to their behaviour |

**Screen components.** Headline focused on the benefit (“Unlock full solutions to see every explanation”), value demonstration (preview of a locked feature), feature comparison, clear pricing, and a specific CTA (“Upgrade to Standard” not “Upgrade”).

**A/B testing readiness.** The popup system must emit events: `popup_impression`, `popup_dismiss`, `popup_cta_click`, `upgrade_complete`. The trigger type and timing are the primary test variables; later triggers generally yield higher conversion than early triggers.

**No dark patterns.** The dismiss action must be visible and functional. No pre-checked upgrade boxes, no hidden cancel paths, no fake countdown timers without a real deadline.

---

## **11\. Push Notifications and Re-engagement**

### **11.1 Categories and frequency control**

| Category | Triggers | Frequency cap | Opt-out |
| ----- | ----- | ----- | ----- |
| **Transactional / learning** | Result ready, new test published, daily test available, streak broken | Per-user daily cap | Limited (part of purchased product) |
| **Habit / engagement** | Streak reminder, inactivity nudge | Daily cap; quiet hours | Full |
| **Promotional** | Limited-time offer, bundle launch, price drop | Weekly cap; campaign-level | Full; separate from learning |

### **11.2 Event triggers**

`daily_test_available`, `test_series_test_published`, `mock_test_result_ready`, `streak_achieved`, `streak_broken`, `quiz_failed`, `subscription_expiring`, `subscription_expired`, `bookmark_mastered`, `pdf_product_purchased`, `popup_upgrade_complete`.

### **11.3 Timing and re-engagement rules**

**P0 — Streak recovery window.** Send within the first 2 hours of a broken streak; this window has the highest recovery rate. If no response in 48 hours, escalate to a lower-friction re-entry point.

**P0 — Inactivity segmentation.** A learner who completed at least one test in week one but has no completed test in 7 days is a re-engagement priority. A learner who never started requires a different message.

**P0 — Streak-active power users** (streak ≥ 7 days) are the most likely upgrade candidates; they receive upgrade-oriented messaging, not the same “don't forget to practice” copy sent to dormant users.

### **11.4 Hard constraints**

Be brief; make the action clear; respect frequency caps; personalise to progress; require opt-in and preference control; send at likely engagement times (late morning or early evening, avoiding late night and early morning); track open, click-through, and conversion rates.

### **11.5 Content constraints**

**P0 — Deep link** to the specific test, result, bookmark, or offer.

**P0 — Quiet hours and daily cap.** Platform-level quiet-hours window (default 22:00–08:00) and per-user daily cap (default 2).

**P0 — Owner campaign control.** Create, schedule, segment-target, and view delivery and conversion metrics.

### **11.6 Free-tier push notification infrastructure and cost (New in v2.0)**

The MVP is web-first and the owner may have budget constraints. The notification pipe itself is **free** on both iOS and Android: Firebase Cloud Messaging (FCM) is listed as no-cost on every Firebase plan, and Apple's APNs charges nothing for delivery. What costs money is the **dashboard, targeting, and saved operational time**.

**Cost comparison for MVP 01:**

| Service | Free allowance | First paid tier | Best for |
| ----- | ----- | ----- | ----- |
| **Firebase Cloud Messaging (FCM)** | Unlimited messages, no-cost | No paid tier for messaging | Engineering-led setup; web and Android |
| **OneSignal** | Free up to 1,000 monthly active users | \~$0.012/user/monthplus~$19/month platform fee | Dashboard, segmentation, A/B testing without custom build |
| **Webpushr** | Free up to 10,000 subscribers | — | Website-only browser push |
| **Amazon SNS** | 1 million mobile pushes/month free | \$0.50 per million after | High-volume mobile push |

**Recommendation for MVP 01:** Use **FCM for delivery** (free) and build the owner-facing campaign dashboard on top of the event schema already defined in Section 11.2. If the owner needs segmentation and A/B testing before engineering bandwidth exists, **OneSignal's free tier up to 1,000 MAU** is a zero-cost bridge. Do not budget for a paid marketing platform at launch.

**Operational note on permissions.** On Android 13 and higher, notifications are off by default until the user grants permission; iOS has always required permission. Push audiences are therefore a subset of the install base, and in-app messages (Section 10.4) reach the users who declined push.

---

## **12\. Analytics**

### **12.1 Candidate-side**

**P0 — Basic attempt analytics:** score, accuracy, time spent, per-question correctness.

**P0 — Series-level aggregation:** list view of each test's score, accuracy, and completion status.

**P1 — Subject and topic performance**, **cross-test trend**.

**P2 — Rank and percentile** (dependent on candidate scale).

### **12.2 Owner-side**

**P0 — Product performance:** revenue by product, purchases by plan type, active and expiring subscriptions, refund rate, print order volume.

**P0 — Free-to-paid conversion:** daily free test participation, free series completion, upgrade conversion rate, time from first free test to first purchase, **popup-attributed conversions**.

**P0 — Content quality signals:** most-bookmarked questions, most-failed questions, most-attempted tests, PDF open and download counts, free PDF lead capture count.

**P1 — Notification performance:** open rate, CTR, conversion rate by category and trigger.

**P1 — Affiliate performance:** referrals, conversion rate, commission liability.

---

## **13\. Data Model (Core Entities — Delta from v1.0)**

The v1.0 entities remain. The following entities are **added or extended**:

| Entity | Key fields | Change |
| ----- | ----- | ----- |
| **Role / Permission** | role\_id, name, permissions\[\] | New — RBAC |
| **UserRole** | user\_id, role\_id, scope, assigned\_by, assigned\_at | New |
| **AuditLog** | actor\_id, action, entity\_type, entity\_id, before, after, timestamp, ip | Extended — before/after mandatory |
| **Coupon** | coupon\_id, code, type (percent/fixed/price), value, combinable, usage\_limit\_total, usage\_limit\_per\_user, valid\_from, valid\_to, applicable\_product\_ids\[\] | New |
| **CouponRedemption** | redemption\_id, coupon\_id, user\_id, order\_id, discount\_applied, timestamp | New |
| **PopupEvent** | event\_id, user\_id, popup\_id, trigger\_type, action (impression/dismiss/cta\_click), timestamp | New |
| **PrintOrder** | order\_id, user\_id, print\_product\_id, shipping\_address, status, fulfilment\_ref, created\_at | New |
| **Bundle** | bundle\_id, bundle\_type (standard/mega), parent\_bundle\_id (nullable), product\_ids\[\], bundle\_price, validity | Extended |
| **PricingPlan** | plan\_id, product\_id, plan\_type, price, validity, status, combinable | Extended — combinable flag |
| **ImportLog** | import\_id, actor\_id, file\_ref, row\_count, imported\_count, error\_count, timestamp | New |
| **NotificationEvent** | event\_id, user\_id, event\_type, payload, channel, sent\_at, opened\_at, clicked\_at | Unchanged |
| **Bookmark** | bookmark\_id, user\_id, question\_id, subject\_id, topic\_id, difficulty, source\_contexts\[\], note, status, correctness\_at\_bookmark, created\_at, last\_reviewed\_at | Unchanged |

---

## **14\. Owner-Configurable Matrix (Consolidated)**

| Control | Options | MVP 01 default |
| ----- | ----- | ----- |
| Bookmarking enabled | On / Off | On |
| Bookmark enablement level | Platform / Bundle / Series / Test / Quiz Bank | Series and Test |
| Bookmark content after expiry | Metadata only / Metadata \+ stem / Full lock | Metadata only |
| Bookmark free-tier quota | Unlimited / N / Paid only | Unlimited |
| PDF encryption | DRM / None | DRM for paid; None for free lead magnets |
| PDF download | View-only / Download / Limited | View-only for paid; download for free |
| PDF watermark | None / Logo / User email / User ID | User email for paid |
| Free test per day | 1 / N / Unlimited | 1 |
| Free test question count | Configurable | 30–40 |
| Free test solution visibility | Visible / Locked / Delayed | Visible |
| Result-page upgrade CTA | On / Off | On |
| Popup frequency cap | Configurable | Max 1 per 7 days per user |
| Coupon stacking | Combinable / Non-combinable per offer | Per offer |
| Subscription grace period | 0 / 7 / 14 / 30 days | 7 days |
| Test series expiry grace period | 0 / 7 / 14 / 30 days | 7 days |
| Push daily cap | Configurable | 2 per day |
| Push quiet hours | Configurable | 22:00–08:00 |
| Promotional notification opt-out | Separate from learning | Required |
| Pricing plan lock after publish | On / Off | On |
| Bundle bookmark toggle separate from product | On / Off | On |
| Print order fulfilment partner | Configurable | Required if print products exist |
| Audit log retention | Configurable | Minimum 12 months |

---

## **15\. Priority Matrix (Delta — New and Changed Items)**

| Priority | Feature | Module |
| ----- | ----- | ----- |
| **P0** | RBAC with Super Admin / Content Admin / Commerce Admin / Affiliate / Support roles | Admin |
| **P0** | Audit trail with before/after values and tamper-evident storage | Admin |
| **P0** | NTA-compliant question palette: five states, Save & Next, Mark for Review & Next, section navigation, server timer | Mock Test |
| **P0** | Bulk import pipeline: upload → parse → validate → preview → duplicate detection → transactional commit → report | Admin |
| **P0** | Coupon engine: percent / fixed / fixed-price, combinable flag, best-discount selection, usage limits | Monetization |
| **P0** | Mega Bundle as nested bundle with flattened entitlement resolution | Monetization |
| **P0** | Print product as add-on with order capture and fulfilment handoff | Monetization |
| **P0** | In-app popup triggers: feature gate, usage limit, trial expiry, time-based, context-triggered | Conversion |
| **P0** | Popup event schema for A/B testing readiness | Conversion |
| **P0** | Free PDF lead magnet with lead capture and open/download tracking | Acquisition |
| **P1** | AI-assisted bulk import parsing for degraded documents | Admin |
| **P1** | Bulk coupon generation for campaigns | Monetization |
| **P1** | Auto-applied offers (no code entry) | Monetization |
| **P1** | Print order status tracking | Monetization |
| **P1** | Affiliate management dashboard: referrals, commissions, payouts | Monetization |
| **P1** | OneSignal free-tier bridge for segmentation if engineering bandwidth is constrained | Notifications |

All v1.0 P0/P1/P2 items not listed here remain as specified in the original priority matrix.

---

## **16\. Explicitly Out of Scope for MVP 01**

* Video solutions and AI study plans  
* All India Rank and percentile (dependent on candidate scale)  
* Adaptive difficulty and personalised recommendations  
* SCORM import, API, SSO  
* Native mobile app (web-first; push via FCM and in-app messages)  
* Offline center integration and warehouse/inventory management for print  
* Multi-level affiliate network (single-tier affiliate management is in scope as P1)  
* Spaced repetition scheduling engine

---

## **17\. Success Metrics (Consolidated)**

| Metric | Validates |
| ----- | ----- |
| Free-to-paid conversion rate within 30 days | Daily free test and result-page CTA |
| Free test series completion rate | Free product engagement |
| Paid test series activation rate | Purchasers actually start the series |
| Bookmark adoption rate and bookmark-to-mastery rate | Revision loop usage and outcomes |
| Subscription renewal rate | Catalogue retention value |
| Bundle and Mega Bundle attach rate | Average order value lift |
| Popup impression-to-upgrade conversion rate | Upsell trigger effectiveness |
| Push click-through rate by trigger; opt-out rate | Notification relevance and frequency controls |
| PDF open and completion rate; free PDF lead capture count | Study material consumption and lead quality |
| Coupon redemption rate and discount cost as % of revenue | Promotional efficiency |
| Audit log completeness (zero unlogged privileged actions) | Governance and compliance |

---

## **18\. Conclusion**

MVP 01 is a **governed commerce-and-retention system**. Four architectural decisions determine whether it works:

**First, entitlement is a first-class server-side service.** Every surface — mock test, test series, bookmark, PDF, retry quiz, print add-on — resolves access through the same grant check at the moment of open. A bookmark is a pointer, not a licence.

**Second, the exam interface follows NTA CBT conventions.** The five-state question palette, Save & Next, Mark for Review & Next, section navigation, and server-set timer are not cosmetic; candidates preparing for NTA exams must build the correct interaction habits inside the platform.

**Third, the owner operates through RBAC and audit, not shared super-admin credentials.** Content Admins build questions; Commerce Admins set prices and coupons; Affiliates see only their own dashboard; every privileged action is logged with before/after values. This is what makes the platform sellable to multiple institutions with different commercial policies.

**Fourth, the monetization machinery — pricing plans, coupons, bundles, Mega Bundles, popups, and print add-ons — must be configurable without engineering work.** The free-to-paid ladder is a product structure, not a marketing campaign. The coupon engine, popup triggers, and notification frequency caps are owner-configurable switches, not code changes.

Everything else — video solutions, rank, AI plans, offline centres, spaced repetition — is a V2 or V3 investment that depends on the data and revenue this MVP is designed to generate.

## **19\. Owner, Admin, and Sub-Admin Dashboards**

### **19.1 Design principle: dashboards are decision systems, not reporting layers**

Most LMS dashboards fail for design and governance reasons, not technical ones. They confuse activity data — logins, clicks, page views — with decision-ready insight. Activity data is only useful when it answers an operational question: which learners are falling behind right now, which course step is creating abandonment, which cohort needs intervention today.

A dashboard that only shows volume metrics creates visibility without action. A common failure pattern is metric overload: completion rates, enrollments, quiz averages, total sessions, time spent, and badges all on one screen, disconnected from the outcomes the owner actually cares about — compliance completion by deadline, speed to proficiency, readiness, and revenue.

The rule for MVP 01: **if a metric does not support a real decision, it does not belong in the primary view.**

### **19.2 Role-specific dashboard views**

Different roles need different views. When one dashboard tries to serve everyone equally, it serves no one well. Instructors need to see who is stuck and why; managers need to know who is not ready; executives need to see risk, trend, and impact.

MVP 01 requires **four distinct dashboard views**:

| Role | Primary decisions | Dashboard view |
| ----- | ----- | ----- |
| **Owner / Super Admin** | Revenue, growth, risk, product performance | Executive view: revenue trend, free-to-paid conversion, subscription health, content quality signals, risk hotspots |
| **Content Admin** | Which questions and tests are working | Content view: question performance, most-failed questions, most-bookmarked questions, import status, test completion rates |
| **Commerce Admin** | Pricing, coupons, bundles, refunds | Commerce view: sales by product and plan type, coupon redemption, bundle attach rate, refund rate, expiring subscriptions |
| **Support Agent** | Which learners need help right now | Support view: inactive learners, failed attempts, open tickets, subscription expiring, recent signups |

### **19.3 Owner dashboard — required metrics**

**P0 — Revenue and commercial health**

* Revenue by product, plan type, and time period  
* Active subscriptions, expiring subscriptions, and churn  
* Average order value, bundle attach rate, coupon discount cost as a percentage of revenue  
* Free-to-paid conversion rate within 30 days and time from first free test to first purchase

**P0 — Risk and intervention**

* Learners behind schedule or inactive  
* Low-engagement cohorts  
* Repeated assessment failures  
* Subscription expiration risk

**P1 — Content quality**

* Most-bookmarked questions per subject and topic  
* Most-failed questions  
* PDF open and completion rates  
* Free PDF lead capture count

### **19.4 Admin and sub-admin dashboard permissions**

Sub-admins must see only the data and actions relevant to their role. LinkedIn Learning’s permission model is a useful reference: sub-admin permissions are segmented into Groups, People & licenses, Content, Reports, and Other, and access can be restricted to **specific groups** rather than the entire organization. If a sub-admin is restricted to specific groups, they cannot view data from other groups.

**MVP 01 requirement:** The RBAC system defined in Section 2.4 must carry through to the dashboard layer. A Content Admin must not see revenue. A Commerce Admin must not see question-level content performance. A Support Agent must see only the learners and tickets assigned to them.

### **19.5 Dashboard data refresh and export**

**P0 — Data freshness.** The dashboard must show the last-refreshed timestamp and support a manual refresh. Real-time is not required for MVP 01; near-real-time (within minutes) is sufficient.

**P0 — Export from dashboard.** Every dashboard view that supports a decision must support export to CSV. Learnyst’s pattern is a strong reference: apply search, filters, or columns, then click Export; the export is emailed as a CSV; every export is listed in an Export History page with the file, who exported it, when, its status, and the number of records; the download link works for 24 hours.

**P1 — Scheduled reports.** A weekly or monthly report delivered by email to the owner.

### **19.6 Owner-configurable dashboard controls**

| Control | Options | MVP 01 default |
| ----- | ----- | ----- |
| Dashboard role views | Owner / Content / Commerce / Support | All four enabled |
| Sub-admin data scope | All groups / Specific groups | Specific groups |
| Export permission by role | Allowed / Restricted | Owner and Commerce Admin |
| Export link validity | 24 hours / 7 days | 24 hours |
| Export history visibility | Owner only / Admin | Owner and Super Admin |
| Scheduled report delivery | On / Off | Off (P1) |

---

## **20\. Learner Data Collection, Management, Export, and DPDP Compliance**

### **20.1 Why this is a compliance requirement, not a feature**

India’s Digital Personal Data Protection Act, 2023 and the Digital Personal Data Protection Rules, 2025 were notified on 13 November 2025\. The Rules require Data Fiduciaries to implement appropriate security safeguards, such as encryption or masking, to protect data and prevent breaches. Educational institutions and EdTech platforms qualify as Data Fiduciaries because they determine the means and purpose of processing personal information of students.

Under the DPDP Act, processing of personal information can only be done on the basis of **consent** from the data principal and on the basis of valid legal grounds. Consent must be **free, specific, informed, unconditional, and provided through clear affirmative action** — implied consent through acceptance of a privacy policy is no longer sufficient.

MVP 01 must treat learner data as a governed asset, not an uncontrolled by-product.

### **20.2 Data categories collected**

| Category | Examples | Sensitivity | Consent required |
| ----- | ----- | ----- | ----- |
| **Identity** | Name, email, mobile, address | Personal | Yes |
| **Account and access** | Login count, last active, signup date, role | Personal | Yes |
| **Commercial** | Orders, total spent, plan type, coupon used | Personal \+ financial | Yes |
| **Learning activity** | Attempts, scores, time spent, bookmarks, notes | Personal | Yes |
| **Content interaction** | PDF opens, downloads, test completion | Personal | Yes |
| **Communication** | Notification delivery, open, click | Personal | Yes |
| **Technical** | IP address, device, browser | Personal | Yes |
| **Custom fields** | Any owner-defined field such as city or batch preference | Personal | Yes |

### **20.3 Consent management**

**P0 — Explicit consent capture.** At signup, the learner must give clear affirmative consent for data processing. The consent must state the purpose of collection and cannot be buried in a privacy policy link.

**P0 — Consent status visible in learner records.** Learnyst’s enrollment report includes a Consent Status column that can be turned on. MVP 01 must record and display consent status per learner.

**P0 — Consent withdrawal.** The learner must be able to withdraw consent. When consent is withdrawn, the platform must stop processing and provide a clear path for account deletion or data erasure.

**P0 — Child data handling.** The DPDP Act classifies anyone below 18 years of age as a “child” and mandates additional obligations for data fiduciaries. EdTech platforms must obtain verifiable parental consent before processing children’s data, except for limited teaching and safety purposes.

**P1 — Consent audit trail.** Every consent grant and withdrawal is written to the audit log with timestamp and source.

### **20.4 Learner data management**

**P0 — Learner profile and custom fields.** The platform must support custom fields defined by the owner, displayed in the learner record and included in exports. Learnyst’s Learners Report shows one row per learner with contact details, login count, last active date, total spent, total orders, signup date, billing address, and custom fields.

**P0 — Search and filter.** Filter learners by email, date range, last active, total spent, enrollment type, product, and custom fields. Learnyst’s filter panel supports field, condition, and value with multiple conditions.

**P0 — Group creation from filtered lists.** After filtering, the admin can save the filtered list as a group for messaging or batch operations. Learnyst supports Create Group and Send Message from reports.

**P0 — Learner record view.** A single learner view showing profile, enrollments, orders, attempts, bookmarks, consent status, and support history.

### **20.5 Data export and portability**

**P0 — CSV export of learner data.** Export learner profiles, enrollments, orders, and activity data as CSV. The export must include the same columns as the on-screen report and must be logged in an Export History page.

**P0 — Export history and audit.** Every export must record: the file, who exported it, when, status, and number of records. The download link must expire after a defined period — 24 hours is the Learnyst default and is a sound security baseline.

**P0 — Data portability format.** Under GDPR-aligned practice and the emerging LMS standards, personal data should be exportable in machine-readable format such as JSON or CSV. TalentLMS supports exporting in CSV, XLS, and SCORM formats; WIA’s LMS standard v1.1 requires data portability in JSON or CSV.

**P1 — API-based export.** A REST or GraphQL endpoint for programmatic export, enabling integration with a CRM or BI tool. Learnyst provides API and SSO at the higher tier.

**P1 — Bulk user import.** CSV import of learners with role assignment. LinkedIn Learning supports granting permissions to new users uploaded in bulk via CSV.

### **20.6 Data retention and deletion**

**P0 — Retention policy.** The owner must configure a retention period for learner data after account closure or subscription expiry.

**P0 — Right to erasure.** The learner has the right to request erasure of personal information unless retention is necessary for the specified purpose or for legal compliance. The platform must provide a deletion workflow and record the deletion in the audit log.

**P0 — Anonymization option.** For analytics, the owner may choose to retain anonymized activity data after erasure of identifiable fields.

### **20.7 Owner-configurable data controls**

| Control | Options | MVP 01 default |
| ----- | ----- | ----- |
| Consent capture at signup | Required / Optional | Required |
| Consent withdrawal path | Self-service / Support-mediated | Self-service |
| Child data parental consent | On / Off | On |
| Custom fields | Configurable | Enabled |
| Export format | CSV / JSON | CSV |
| Export link validity | 24 hours / 7 days | 24 hours |
| Export history retention | 12 months / 24 months | 12 months |
| Data retention after closure | 30 / 90 / 180 days | 90 days |
| API export | On / Off | Off (P1) |
| Bulk user import | On / Off | On |

---

## **21\. Single Sign-On**

### **21.1 Why SSO is in scope for MVP 01**

SSO has moved from nice-to-have to baseline requirement for any LMS deployment beyond the smallest team. Organizations with SSO typically see fewer password reset tickets and a materially stronger security posture. For IT, SSO provides centralized user management, instant deprovisioning, and stronger MFA policies enforced centrally. For compliance, it provides an audit trail of access and easier access reviews.

Learnyst supports SSO and OTP-based two-factor authentication out of the box, and provides Google login/signup for academies. MVP 01 must support SSO at least for institutional buyers and academy owners who want to connect an existing user directory.

### **21.2 Supported protocols**

| Protocol | Purpose | Best for | MVP 01 priority |
| ----- | ----- | ----- | ----- |
| **SAML 2.0** | Authentication (XML assertions) | Enterprise environments with an existing SAML IdP (Okta, Azure AD, Google Workspace) | P0 |
| **OIDC (OpenID Connect)** | Authentication (JSON, built on OAuth 2.0) | Modern cloud IdPs, mobile and SPA scenarios | P0 |
| **OAuth 2.0** | Authorization, not authentication | Mobile apps, SPAs, granular API permissions | P1 (paired with OIDC) |
| **SCIM** | User provisioning and deprovisioning | Keeping LMS user directory in sync with IdP | P1 |

SAML 2.0 is mature and widely supported; OIDC is simpler and used by Google, Microsoft, and many cloud providers. For enterprise buyers, SAML is the safer default; for modern cloud-first buyers, OIDC is the simpler integration.

### **21.3 Supported identity providers**

**P0 — Google Workspace.** Google is the most common IdP for Indian education buyers. Learnyst provides Google login/signup; the same must be supported via SAML or OIDC.

**P0 — Microsoft Entra ID (Azure AD).** Enterprise and institutional buyers commonly use Entra ID. Learnster supports Entra ID single sign-on out of the box; MVP 01 should match this for institutional deals.

**P1 — Okta and Keycloak.** For enterprise buyers with an existing Okta deployment.

### **21.4 SSO configuration requirements**

**P0 — SP-initiated and IdP-initiated flows.** The LMS acts as the Service Provider; the owner’s IdP acts as the Identity Provider. The LMS must support both flows.

**P0 — Attribute mapping.** Map IdP attributes to LMS fields: email, name, role, and group. Role mapping from IdP groups to LMS roles is a P1 capability.

**P0 — Just-in-time provisioning.** On first SSO login, create the learner account automatically with the attributes from the IdP assertion.

**P1 — SCIM provisioning.** Sync user creation, update, and deletion from the IdP to the LMS without manual admin work. SCIM reduces manual admin work and keeps the IdP and LMS user directories consistent.

**P1 — SSO enforcement per product or cohort.** Allow the owner to require SSO for a specific cohort or product, while keeping password login for others.

### **21.5 SSO and existing authentication**

**P0 — Coexistence.** SSO must coexist with email/password and Google social login. A learner without an SSO-enrolled organization can still use email/password.

**P0 — 2FA.** OTP-based two-factor authentication must be available for non-SSO accounts. Learnyst supports OTP-based 2FA out of the box.

**P0 — Session and logout.** SSO logout must terminate the LMS session and, where supported, the IdP session (single logout).

### **21.6 Owner-configurable SSO controls**

| Control | Options | MVP 01 default |
| ----- | ----- | ----- |
| SSO enabled | On / Off | Off |
| Protocol | SAML 2.0 / OIDC | SAML 2.0 |
| Identity provider | Google / Microsoft / Okta / Custom | Configurable |
| JIT provisioning | On / Off | On |
| SCIM provisioning | On / Off | Off (P1) |
| SSO enforcement | Optional / Required for cohort | Optional |
| Role mapping from IdP groups | On / Off | Off (P1) |
| Fallback password login | On / Off | On |

---

## **22\. Support System: WhatsApp, Telegram, and Self-Hosted Ticketing**

### **22.1 Design principle: support is part of the funnel, not a cost centre**

A learner who cannot get help will not renew. The support channel must be where the learner already is, not where the platform prefers them to be. In the Indian market, that means **WhatsApp** for most learners and **Telegram** for the more technical or community-oriented segment.

The economics are decisive: WhatsApp and Telegram support is **free or near-free at the entry level**, which matters for an MVP with constrained owner budget. The paid tier is optional and only justified when volume grows.

### **22.2 WhatsApp support**

**Cost model.** WhatsApp Business API access through Meta is free; implementation is not. Meta moved from per-conversation to per-message pricing on 1 July 2025, and charges only when a template message is delivered. Non-template messages are free inside an open 24-hour customer service window. Template rates vary by category — marketing, utility, authentication, service — and by the learner’s country.

**The 24-hour window rule.** When a learner sends a business a message, a 24-hour window opens and any message type can be sent free. Outside that window, only pre-approved template messages can be sent, and they are charged.

**Practical design implication.** End each lesson or result notification with a question that invites a reply. Every reply reopens the window for another 24 hours, so an engaged learner costs almost nothing. Use a short utility template such as “Your Tuesday practice test is ready. Reply START” to bring a quiet learner back; the conversation then flows free-form inside the new window. Track the window per learner and fall back to a template when it has closed.

**MVP 01 options:**

| Option | Cost | Suitable for |
| ----- | ----- | ----- |
| **WhatsApp Business App** (free) | Free messaging, manual replies | Small owner team; no automation |
| **WhatsApp Business API via Meta** | API access free; per-template charges | Automated notifications, CRM logging, scale |
| **WhatsApp Business API via a provider (Wati and similar)** | Provider fee, zero-fee setup possible | Owners who want a dashboard without building one |

The WhatsApp Business App is sufficient for MVP 01 if the owner team can reply manually. The API becomes necessary when support volume justifies automation and CRM logging.

### **22.3 Telegram support**

**Cost model.** Telegram bots message users for free by default but cannot start a conversation with a user who has not started the bot. This is a fundamental constraint: the learner must opt in by messaging the bot first.

**What Telegram is good at.** Telegram supports interactive buttons, native quiz-mode polls, and bot commands. It is effective for daily micro-lessons, spaced-repetition quizzes, homework reminders, and a tutor that answers questions in chat. It is weak for long reading, diagrams, and video lessons with progress tracking — chat should be the front door and habit loop, not the whole classroom.

**Existing implementations.** Moodle Telegram bots provide a student dashboard with course overview, assignments, and grades in real time. Telegram course bots deliver lessons, run quizzes, track progress, and schedule live sessions. A self-learning LMS chatbot built on Telegram has been used in India for rural digital skilling at extremely low cost.

**MVP 01 recommendation.** Telegram is a **P1 channel**, not P0. It is free and powerful, but it requires the learner to opt in by starting the bot, which limits reach. WhatsApp reaches the learner where they already are; Telegram reaches the learner who chooses to engage more deeply.

### **22.4 Self-hosted ticketing as the fallback**

WhatsApp and Telegram are communication channels, not ticket systems. When support volume grows, the platform needs a ticket record with status, priority, assignee, and history.

**Free and open-source options:**

| Option | Architecture | Best for |
| ----- | ----- | ----- |
| **AWP Support Desk** | WordPress plugin, self-hosted database | Owners already on WordPress; tickets live in their own database |
| **FreeITSM** | Open-source ITSM platform with 17 modules | Owners who want a full service desk |
| **Academic Ticket System (Moodle plugin)** | Native Moodle helpdesk with real-time alerts and department routing | Owners on Moodle |

For MVP 01, a **lightweight in-app support form that creates a ticket record** is sufficient. The ticket can be answered via WhatsApp or email; the ticket record provides the audit trail. A full helpdesk platform is P1.

### **22.5 Support channel priority for MVP 01**

| Priority | Channel | Cost | Requirement |
| ----- | ----- | ----- | ----- |
| **P0** | In-app support form → ticket record | Near-zero | Ticket entity, status, assignee, history |
| **P0** | Email support | Near-zero | Shared inbox, response SLA |
| **P1** | WhatsApp Business App (manual) | Free | Manual reply within business hours |
| **P1** | WhatsApp Business API (automated templates) | Per-template charges | Meta Business account, template approval |
| **P1** | Telegram bot (opt-in) | Free | Bot token, learner starts the bot |
| **P2** | Self-hosted helpdesk (AWP Support Desk or FreeITSM) | Hosting cost | Ticket sync with LMS user records |

### **22.6 Owner-configurable support controls**

| Control | Options | MVP 01 default |
| ----- | ----- | ----- |
| Support channels enabled | In-app / Email / WhatsApp / Telegram | In-app and email |
| WhatsApp mode | App / API | App (manual) |
| Telegram bot | On / Off | Off |
| Ticket statuses | New / Open / Pending / Resolved / Closed | Configurable |
| Ticket assignment | Manual / Auto by category | Manual |
| Response SLA display | On / Off | On |
| Support history visible to learner | On / Off | On |

---

## **23\. Updated Owner-Configurable Matrix (Additions)**

| Control | Options | MVP 01 default |
| ----- | ----- | ----- |
| Dashboard role views | Owner / Content / Commerce / Support | All four |
| Sub-admin data scope | All groups / Specific groups | Specific groups |
| Export permission by role | Owner \+ Commerce / Restricted | Owner \+ Commerce |
| Export link validity | 24 hours / 7 days | 24 hours |
| Consent capture at signup | Required / Optional | Required |
| Child data parental consent | On / Off | On |
| Export format | CSV / JSON | CSV |
| Data retention after closure | 30 / 90 / 180 days | 90 days |
| SSO enabled | On / Off | Off |
| SSO protocol | SAML 2.0 / OIDC | SAML 2.0 |
| SSO identity provider | Google / Microsoft / Okta / Custom | Configurable |
| SSO enforcement | Optional / Required for cohort | Optional |
| Support channels | In-app / Email / WhatsApp / Telegram | In-app \+ email |
| WhatsApp mode | App / API | App |
| Telegram bot | On / Off | Off |

---

## **24\. Updated Priority Matrix (Additions)**

| Priority | Feature | Module |
| ----- | ----- | ----- |
| **P0** | Owner, Content, Commerce, and Support dashboard views | Dashboard |
| **P0** | Sub-admin data scope restricted to specific groups | Dashboard / RBAC |
| **P0** | Dashboard metrics tied to decisions, not activity volume | Dashboard |
| **P0** | Learner profile with custom fields, search, filter, and group creation | Data Management |
| **P0** | CSV export with export history and 24-hour link expiry | Data Management |
| **P0** | Explicit consent capture, consent status in learner record, consent withdrawal | Compliance |
| **P0** | Child data parental consent | Compliance |
| **P0** | Right to erasure workflow with audit log | Compliance |
| **P0** | SAML 2.0 and OIDC SSO with Google Workspace and Microsoft Entra ID | SSO |
| **P0** | JIT provisioning on first SSO login | SSO |
| **P0** | In-app support form creating a ticket record | Support |
| **P0** | Email support with shared inbox | Support |
| **P1** | Scheduled dashboard reports | Dashboard |
| **P1** | API-based learner data export | Data Management |
| **P1** | Bulk user import via CSV | Data Management |
| **P1** | SCIM provisioning | SSO |
| **P1** | Role mapping from IdP groups to LMS roles | SSO |
| **P1** | WhatsApp Business App manual support | Support |
| **P1** | WhatsApp Business API with template messages | Support |
| **P1** | Telegram bot for opt-in learners | Support |
| **P2** | Self-hosted helpdesk integration (AWP Support Desk or FreeITSM) | Support |

---

## **25\. Conclusion (Updated)**

MVP 01 is a **governed, data-aware commerce and retention system**. The four architectural decisions from v2.0 remain, and three more are now mandatory:

**Fifth, the owner must see decisions, not activity.** A dashboard that shows logins and clicks without answering “which learners need intervention today” is a reporting layer, not a decision system. The Owner, Content, Commerce, and Support views must each answer a small set of recurring operational questions, and sub-admin access must be scoped to specific groups so the support and content teams see only what their role requires.

**Sixth, learner data is a governed asset under the DPDP Act.** Consent must be free, specific, informed, unconditional, and given through clear affirmative action. Consent status must be visible in the learner record. Child data requires parental consent. Export must be CSV or JSON with an expiry on the download link, and every export must be logged. The right to erasure must have a workflow, not a promise.

**Seventh, support must live where the learner already is — at a cost the MVP can bear.** WhatsApp Business App is free and sufficient at launch; the API is a paid step-up when volume justifies it; Telegram is a free opt-in channel for the engaged segment; a self-hosted ticket record provides the audit trail without a paid helpdesk. The 24-hour WhatsApp window is a design constraint, not a limitation to work around: invite a reply at the end of every learning interaction and the conversation stays free.

Everything else — video solutions, rank, AI plans, offline centres, spaced repetition, paid helpdesks — remains a V2 or V3 investment that depends on the data and revenue this MVP is designed to generate.

