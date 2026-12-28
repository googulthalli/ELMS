# Round-13 — Android toolchain evidence and readiness addendum

**Observation date:** 2026-12-28 UTC  
**Repository:** `googulthalli/ELMS`  
**Product:** KVR Studies  
**Working branch:** `audit/round13-android-toolchain-and-readiness-2026-12-28`  
**Base / audited integration branch:** `research/learnyst-competitor-product-features-2026-12-27`  
**Base SHA at branch creation:** to be read from PR metadata; no guessed value is recorded here.  
**Default branch:** `main` (not modified)  
**Scope:** Source-backed Android toolchain compatibility and S1a verification correction. Documentation only.

## 1. Purpose

The KVR Studies architecture direction accepts native Kotlin + Jetpack Compose for Android, but ELMS has no Android Gradle project or Gradle wrapper yet. This note records an evidence-based candidate toolchain, its compatibility constraints, decisions that remain open, and a reproducible implementation/verification sequence for the future Android shell.

This is not an instruction to create an Android app manifest, select minSdk, provision signing keys, or publish an app.

## 2. Observed repository state

As of the live repository inspection on 2026-12-28:

- ELMS is the owner-confirmed canonical repository for KVR Studies web and Android.
- Architecture direction has been owner-approved for Django/DRF modular monolith, server-rendered-first web, native Kotlin/Compose Android and PostgreSQL 18 candidate.
- S1a Django backend foundation exists in draft PR #16.
- No Android Gradle wrapper, `settings.gradle(.kts)`, Android app module, `AndroidManifest.xml`, Kotlin source or Android CI workflow was established by the audited PR state.
- PR #16 code/test verification was successful at `5766d6861fd9ee13245b0faff290a646a2339664` (workflow run 52211406065). Its branch head later advanced to `35bfeea85270eee5dcb2e666fa55ba2e01fd6280` with a documentation-only audit update. Do not state that the later head itself was tested unless a new run confirms it.
- PR #16 remains a draft, unmerged backend-foundation increment.

## 3. Official Android toolchain evidence

Evidence was retrieved from official Android Developers pages on 2026-12-28 UTC. These are compatibility observations, not an approved final project pin set.

### 3.1 Android Gradle Plugin 9.4.0

Official release notes: https://developer.android.com/build/releases/agp-9-4-0-release-notes

The AGP 9.4.0 release notes state:

| Component | Minimum / default listed by AGP 9.4.0 | Meaning |
|---|---:|---|
| Gradle | 9.6.0 | Wrapper must use a compatible Gradle release |
| JDK | 17 | AGP build execution requires JDK 17 |
| SDK Build Tools | 36.0.0 | Build-tools baseline |
| NDK | Not required by default; documented default 28.2.13676358 | Do not add NDK unless a native dependency requires it |
| Maximum supported Android API level | 37 | This is not the app's minSdk |

Official compatibility table: https://developer.android.com/build/releases/about-agp

AGP 9.4 is therefore a reasonable candidate for a new project as of this observation, but not selected solely because it is the newest listed release. Confirm Kotlin/Compose plugin compatibility and IDE support at implementation time. Consider whether a slightly older stable AGP offers a lower-risk compatibility surface if required plugins lag.

### 3.2 Gradle wrapper and JDK

Candidate baseline if AGP 9.4.0 is selected:

- Gradle Wrapper 9.6.0.
- JDK 17 for Gradle/AGP execution.
- Pin exact distribution and checksum verification in `gradle-wrapper.properties` / wrapper validation policy.
- Do not rely on a developer's globally installed Gradle.
- Record the exact Gradle distribution SHA-256 using official Gradle distribution checksum sources.
- CI must use the wrapper committed to the repository.

The AGP compatibility table is the authority for AGP-to-Gradle pairing; avoid substituting an independently latest Gradle version.

### 3.3 Kotlin and Compose compatibility

Do not guess Kotlin, Compose compiler plugin, Compose BOM or AndroidX library versions from a version number mentioned in a previous report.

Before creating the project, retrieve the current official:
- Kotlin Gradle plugin release notes and compatibility table.
- Compose Compiler Gradle plugin requirements for the exact Kotlin line.
- Compose BOM release mapping.
- AndroidX Activity, Lifecycle, Navigation and test library compatibility as actually required by the selected architecture.
- Android Studio stable channel compatibility for the selected AGP and Kotlin.

The Compose compiler plugin must follow the official Kotlin/Compose compatibility model for the exact selected Kotlin version. The Compose BOM aligns supported Compose library versions; it does not version the Kotlin compiler, AGP, Gradle, Android Gradle plugin, or every AndroidX library. Keep those pins explicit.

Primary sources:
- https://developer.android.com/develop/ui/compose/bom
- https://developer.android.com/develop/ui/compose/compiler
- https://kotlinlang.org/docs/gradle-configure-project.html
- https://developer.android.com/studio/releases

**Status:** Kotlin/Compose exact pins NOT SELECTED in this addendum. A fresh check at the point of implementation is mandatory.

### 3.4 Google Play target API policy is not minSdk

Google Play policy source: https://support.google.com/googleplay/android-developer/answer/16561298

The current official policy page accessed 2026-12-28 states that new apps and app updates must target an Android API level within one year of the latest major Android release. The Play Console Help policy page surfaced Android 16 / API 36 as the current target for new apps and updates.

Important distinction:

- `targetSdk` is a Play/platform behavior and submission-policy setting.
- `minSdk` is the lowest Android API level the app supports.
- The AGP maximum tested API level is yet another independent build-tool compatibility property.

Do not derive minSdk from Play target policy, AGP's maximum API, the current device in a developer's hand or an arbitrary common value.

Before setting minSdk, the product owner must approve a supported-device matrix based on the actual KVR learner audience, Android distribution/device telemetry or credible audience research, device memory/storage constraints, browser/web parity requirements, and the support cost of old OS versions. This audience evidence is currently NOT VERIFIED in the repository.

### 3.5 Native dependency posture

Start with no NDK/native dependency. Add native components only where an evidenced feature requires them. For each native dependency, check ABI coverage, device compatibility, memory use, provenance, licence, security advisories, update cadence and Play packaging implications. Any PDF/math/image/GIS rendering library requires a separate T5 review; do not transitively pull renderer dependencies into the learner app by accident.

## 4. Recommended candidate baseline (not yet owner-ratified as exact pins)

| Component | Candidate | Status | Gate before implementation |
|---|---|---|---|
| Language | Kotlin | Architecture-approved direction | Exact stable version and plugin compatibility research |
| UI | Jetpack Compose | Architecture-approved direction | Confirm compiler plugin/BOM and accessibility design |
| AGP | 9.4.0 | Official compatibility evidence retrieved | Confirm IDE, plugin, Kotlin and CI compatibility |
| Gradle | 9.6.0 | Required/default pairing for AGP 9.4.0 | Pin wrapper + checksum; verify on CI |
| JDK | 17 | Required/default pairing for AGP 9.4.0 | Pin CI toolchain and local setup |
| compileSdk | 36 or 37 candidate | AGP supports through API 37; Play target policy currently API 36 | Align target API and test SDK availability |
| targetSdk | API 36 candidate | Current Play policy page says API 36 for new apps/updates | Re-check Play policy at submission time |
| minSdk | TBD | Not selected | Audience/device/support evidence + owner approval |
| Compose BOM | TBD | Not selected | Official release map and tested dependency set |
| Android Studio | Compatible stable version TBD | Not selected | Verify exact AGP compatibility |
| CI | GitHub Actions read-only Android build/test workflow | Proposed | Workflow approval, pinned actions, SDK setup and exact check evidence |
| Signing | No signing credentials in repo/CI yet | Deferred | Release process, protected secrets and owner approval |

Do not copy this table directly into a version catalog without closing the TBD fields.

## 5. Android S1b implementation plan

### Slice S1b.0 — compatibility and device decision

Outputs:
- Confirm official current Kotlin/AGP/Gradle/JDK/Compose/Android Studio compatibility.
- Confirm compileSdk and targetSdk policy.
- Prepare a device/minSdk evidence brief from owner-provided audience information or measured data.
- Review any selected plugin's compatibility.
- Record ADR-0004 or a dated addendum with exact pins, rejected alternatives, source URLs, access dates and update triggers.

Exit: exact toolchain pins approved; minSdk either approved from audience evidence or explicitly deferred with a justified supported scope.

### Slice S1b.1 — clean Android shell

Only after S1b.0 approval:
- Add Gradle wrapper, settings/build scripts, version catalog, app module and manifest.
- Add Kotlin/Compose entry screen with no business logic.
- Keep networking/auth/payment absent.
- Add a basic navigation boundary only if the first journey needs it.
- Add unit test and instrumented smoke test if runner/device availability supports them.
- Add a read-only CI workflow with least privilege and full-SHA-pinned actions, after exact commands and SDK setup are verified.
- Add a reproducible local setup README.

Exit: clean clone can run wrapper sync, lint/analysis, unit tests and assemble debug on documented JDK; CI reports exact SHA and all checks.

### Slice S1b.2 — accessibility and device baseline

- Compose semantics and accessible labels.
- TalkBack traversal and touch-target validation.
- Font scaling / display scaling.
- Landscape/portrait and compact screen behavior.
- Offline, intermittent-network and process-death/resume behavior for future journeys.
- Telugu glyph rendering and line-breaking on actual supported device/emulator configurations.
- Manual verification with representative assistive technology; automated checks are not certification.

Exit: documented test matrix and evidence for the actual shell and agreed devices/locales.

### Slice S1b.3 — API contract consumer

Wait until the backend authentication and attempt API contract is stable. Generate/handwrite clients only from approved schema. Test error, auth expiry, replay and idempotency semantics; do not reproduce server authority in the client. No parallel client work against unstable endpoints.

## 6. Release and security requirements

Before a real Android release:
- Play Console ownership and app signing model approved.
- Signing keys protected outside repository and isolated from pull-request CI.
- Release build artifact identity, source SHA, build workflow, dependency lock and digest retained.
- App privacy disclosures and data-safety answers reviewed against actual SDK/data behavior.
- Permissions minimized and justified.
- Network security config reviewed; no cleartext traffic in release.
- Deep links, exported components, backup/restore and WebView use reviewed.
- Dependency/SCA and static analysis findings dispositioned.
- Crash/ANR/critical journey monitoring selected and tested.
- Internal/closed test rollout, staged exposure, rollback/stop criteria and support procedure approved.
- Play policy rechecked on the actual submission date.

No Play Console action, app signing setup, public release or production distribution is authorized by this note.

## 7. Human decisions still required

1. Confirm the proposed AGP 9.4.0 / Gradle 9.6.0 / JDK 17 combination after exact Kotlin/Compose compatibility checks.
2. Approve exact Kotlin and Compose BOM versions after source research.
3. Provide or approve the evidence basis for minSdk and supported device matrix.
4. Confirm whether Android shell should be stacked on the S1a backend PR or wait for S1a integration; do not silently rebase/merge.
5. Approve any Android CI workflow if the existing S1a CI authorization does not explicitly cover it.
6. App signing and Play Console release decisions remain release gates.

## 8. S1a CI wording correction required

The S1a PR body and Issue #5 history disagree in one sentence. PR #16 accurately distinguishes the code/test SHA `5766d6861fd9ee13245b0faff290a646a2339664` from the later documentation-only current branch head `35bfeea85270eee5dcb2e666fa55ba2e01fd6280`. However, Issue #5's appended Round-12 summary states that run 52211406065 passed on the exact current PR head.

Correct wording:

> GitHub Actions run 52211406065 succeeded on code/test head `5766d6861fd9ee13245b0faff290a646a2339664`. The branch later received a documentation-only audit correction, so current PR head `35bfeea85270eee5dcb2e666fa55ba2e01fd6280` is not itself the tested SHA. Application source, lockfile and workflow were unchanged by that documentation-only correction.

The corrected statement must be appended as a clarification; do not erase historical comments or claim the newer head was executed.

## 9. Official research references

All pages accessed 2026-12-28 UTC:

1. Android Gradle Plugin 9.4.0 release notes: https://developer.android.com/build/releases/agp-9-4-0-release-notes
2. Android Gradle Plugin and Gradle compatibility: https://developer.android.com/build/releases/about-agp
3. Compose BOM: https://developer.android.com/develop/ui/compose/bom
4. Compose compiler plugin: https://developer.android.com/develop/ui/compose/compiler
5. Kotlin Gradle configuration: https://kotlinlang.org/docs/gradle-configure-project.html
6. Android Studio releases: https://developer.android.com/studio/releases
7. Google Play target API policy: https://support.google.com/googleplay/android-developer/answer/16561298

Official source facts above should be rechecked before implementation because Android releases and Play submission policy change independently of repository PRs.

## 10. Verification boundary

- Source research was performed against official documentation URLs listed above.
- No Android project or Gradle files were created.
- No Gradle, Kotlin compiler, Android SDK or Android Studio was installed or executed.
- No Android build, test, emulator, device, accessibility or Play submission was run.
- This is a planning and compatibility evidence document, not implementation evidence.
- Android project implementation is blocked on exact toolchain approval and a defensible minSdk/device decision.


## Addendum — refreshed live CI and PR state (2026-12-28 UTC)

A subsequent live GitHub refresh found workflow run **52211610285** on the current S1a PR #16 head `35bfeea85270eee5dcb2e666fa55ba2e01fd6280`. The run completed successfully. Its single job `Django checks and tests` completed these steps successfully:

1. Checkout source without persisting credentials.
2. Set up pinned Python.
3. Set up checksum-verified uv.
4. Verify committed lockfile.
5. Install exactly the resolved dependencies.
6. Run Django system checks.
7. Run backend tests.

This closes the earlier evidence gap about the later S1a docs-only branch head: the current PR #16 head now has a successful run. It still verifies only the Django foundation workflow and four backend tests; it does not establish PostgreSQL integration, Android, learner features, renderer, security scanning, accessibility, production build, deployment or release readiness.

Live PR refresh: PR #1, #16, #18 and #19 all remain OPEN / DRAFT / UNMERGED and were reported mergeable by GitHub at the time of this addendum. The research integration branch remains 147 commits ahead / 0 behind `main` at `7bc6daeea484d91a2ad0d8eb0d171aac1a7f08af`.

No Android project or Android workflow was created; S1b remains a documentation/research stage pending exact Kotlin/Compose compatibility verification and an owner-approved device/minimum-API decision.
