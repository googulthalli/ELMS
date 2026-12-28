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

Evidence was retrieved from official Android Developers, Kotlin and Gradle documentation on 2026-12-28 UTC. Compatibility is version-specific; this table is a candidate, not a claim that a real Android project has compiled.

### 3.1 Android Gradle Plugin 9.4.0

Official release notes: https://developer.android.com/build/releases/agp-9-4-0-release-notes

AGP 9.4.0 compatibility table:

| Component | Version |
|---|---:|
| AGP | 9.4.0 |
| Gradle minimum/default | 9.6.0 |
| JDK | 17 |
| SDK Build Tools | 36.0.0 |
| NDK | Not required by default; documented default 28.2.13676358 |
| Maximum supported Android API | 37 |
| Kotlin Gradle Plugin default listed by AGP notes | 2.2.10 |

Official AGP compatibility source: https://developer.android.com/build/releases/about-agp

Android Studio compatibility table lists Quail 4 (2026.1.4) and Rabbit 1 (2026.2.1) as supporting AGP through 9.4. This is IDE compatibility, not a requirement to select either IDE for CI.

### 3.2 Kotlin version choice — do not select the latest language line without the matching Gradle/AGP pair

Official Kotlin release process: https://kotlinlang.org/docs/releases.html

- Kotlin 2.5.0 was released 2026-12-02 and is the latest stable language release at this observation.
- Kotlin 2.5.20-Beta1, released 2026-12-22, is an Early Access Preview and is not a stable production selection.
- Kotlin 2.4.10 is a bug-fix release from 2026-07-14.

The official Android AGP 9.4 compatibility page shows an example using:
```kotlin
plugins {
    id("com.android.application") version "9.4.0" apply false
    id("org.jetbrains.kotlin.android") version "2.4.10" apply false
}
```

The current Gradle compatibility matrix lists Kotlin 2.5.0 as requiring Gradle 9.9.0 (and Kotlin 2.4.21 as requiring Gradle 9.9.0). AGP 9.4.0 requires Gradle 9.6.0. Therefore, do **not** combine Kotlin 2.5.0 with AGP 9.4.0 / Gradle 9.6.0 and claim the tuple is verified.

Official Gradle compatibility matrix: https://docs.gradle.org/current/userguide/compatibility.html

**Conservative candidate tuple for an initial AGP 9.4 project:**
- AGP 9.4.0
- Gradle 9.6.0
- JDK 17
- Kotlin Gradle Plugin 2.4.10 (the Android AGP 9.4 official example)
- Compose compiler Gradle plugin at the **same Kotlin version** (2.4.10), as the official Compose setup says the compiler plugin is available from Kotlin 2.0+ and is versioned with the Kotlin Gradle plugin.

This tuple is source-supported for planning but still needs a real clean Gradle sync/build and exact plugin compatibility verification before accepted ADR pins. Alternative: use a Gradle 9.9.0-compatible AGP version only after the Android compatibility table confirms that pairing. Do not independently upgrade Gradle beyond an AGP's tested minimum and assume it works.

Compose compiler plugin official setup: https://developer.android.com/develop/ui/compose/setup-compose-dependencies-and-compiler

### 3.3 Compose BOM remains unresolved

Official Compose BOM: https://developer.android.com/develop/ui/compose/bom

The BOM controls aligned Compose library versions; it does not pin the Kotlin compiler, AGP, Gradle, JDK or every AndroidX library. This audit did not independently verify a specific Compose BOM release against the candidate AGP 9.4 / KGP 2.4.10 / Gradle 9.6 tuple. **Do not insert a guessed BOM number into a version catalog.** Recheck the official BOM release mapping at S1b implementation and build-test the candidate.

### 3.4 Android Studio

Official compatibility page: https://developer.android.com/build/releases/about-agp

The current table identifies:
- Quail 4 (2026.1.4): AGP 7.1–9.4.
- Rabbit 1 (2026.2.1): AGP 7.1–9.4.

This indicates a compatible stable IDE line exists. The project must still document a concrete Android Studio version for developer setup; CI should use the Gradle wrapper and explicit JDK/SDK, not a GUI IDE.

### 3.5 Play targetSdk is not minSdk

Official policy: https://support.google.com/googleplay/android-developer/answer/16561298

Google Play's policy states that new apps and updates must target an API level within one year of the latest major Android release. The exact target API and submission deadline must be rechecked at submission time; the policy page's current rule does not itself make minSdk decision.

Keep separate:
- `compileSdk`: API surface used to compile.
- `targetSdk`: runtime behavior/Play submission policy.
- `minSdk`: oldest supported Android OS.
- AGP maximum supported API: build-tool compatibility ceiling.

The minSdk and device coverage for KVR are **NOT SELECTED** because the repository does not contain validated audience device telemetry or owner-approved supported-device scope. Do not invent it.

### 3.6 Native dependency posture

Begin without the NDK/native dependency. Add only when an evidenced capability requires it. Native dependencies require ABI, provenance, licence, security, memory, performance and redistribution review. Any PDF/math/image/GIS renderer dependency must remain outside the learner app unless separately justified and cleared through T5.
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
