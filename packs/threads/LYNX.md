# HushThreads (Lynx build)

## What this is

A copy of the patch pack HushThreads 0.0.19 by SysAdminDoc (https://github.com/SysAdminDoc/HushThreads,
commit 91e19b7), changed in a few places listed below. It patches the Threads app (package
`com.instagram.barcelona`, version 457.0.0.57.74) when you apply it with Morphe. Lynx version:
0.0.19-lynx.1. A "patch" is a recipe that changes the Threads app when you patch it. A "bundle" is the
built pack (a `.mpp` file) that Morphe Manager downloads. The pack is GPL-3.0; its LICENSE and NOTICE are kept.

## Status

Prepared on 2026-12-09 by the scheduled check, NOT published. The published version stays 0.0.18-lynx.1 (it
patches Threads 455.0.0.55.72). 0.0.19-lynx.1 waits for two things:

1. The Threads 457.0.0.57.74 arm64-v8a app file (build 512708508, from APKMirror). The night run could not reach
   Chrome to fetch it, so the bundle has not been applied to the app with `--validate` and has not been start-up
   tested on the emulator.
2. The owner's look at the merge: the Lynx removal of "Trust user-added certificates" conflicted with upstream's
   changes in nine files. It was resolved by taking upstream's additions and keeping nothing of that patch.

Only Threads 457.0.0.57.74 is supported now; 455 no longer is. The bundle needs Morphe Manager 2.10.2 or newer, or
Morphe Desktop 2.6.3 or newer.

## Why it is here

The source was reviewed before it was copied, and Lynx CI builds the bundle from this folder, so what you
install is the code you can read here and not a file somebody else uploaded. It is its own Morphe source,
separate from the main Lynx Patches bundle.

## What Lynx changed

1. Removed the patch "Trust user-added certificates". It rewrote Threads' network security config so that
   certificates a user installs are trusted and Meta's certificate pins are overridden, which lets anyone who
   gets a certificate onto the phone read Threads' traffic. Deleted `TrustUserCertificatesPatch.kt` and its test,
   the settings row and status stub in the extension, its translation rows and its entries in
   `patches-list.json`, `provenance.json`, `README.md` and `scripts/resource-file-allowlist.txt`. The 0.0.19
   merge also dropped the feature's rows from the new Arabic and Russian translations (`ar.tsv`, `ru.tsv` and
   `L10nTranslations.java`, three strings each) and its line in `scripts/resource-file-allowlist.txt` and its entry
   in `patches-list.json`.
2. Removed `morphe-signing.pub`, the upstream author's public bundle-signing key. A Lynx bundle is not signed by
   the upstream author and must not publish their key. `patches/build.gradle.kts` now ignores any signing key in
   the environment and does not read the key file when it is missing, and `BundleVerifier.kt` then checks that the
   bundle is unsigned. The bundle is published unsigned.
3. "Report a problem" (settings screen, Support) now opens https://github.com/xhyxfxxc/lynx-patches/issues/new
   with the versions, phone and switches in the issue body, instead of the upstream author's issue form. Files:
   `ReportProblemForm.java` and two tests; the `contact` link in the `about` block of
   `patches/build.gradle.kts` points to the Lynx issues page too. The Ko-fi link, the source-code credit link and
   the release check (off by default, it only tells you that upstream released something) are unchanged.
4. Marked as a modified version: the bundle is named "HushThreads (Lynx build)", its source and website point to
   this folder, its author reads "SysAdminDoc, modified by xhyxfxxc" (the `about` block in
   `patches/build.gradle.kts`), `NOTICE` has a Lynx section on top of the unchanged original text, and this file
   was added (plus one line in `.gitignore` so git tracks it). Settings titles inside the app still say HushThreads.
5. Version and patch list: the build version is `0.0.19-lynx.1` and `patches-list.json` was regenerated for it
   (33 patches, none of them the removed one).
6. Build fix: the dependency checksum list (`gradle/verification-metadata.xml`) now also accepts the Linux build of
   the Android resource tool aapt2 (checksum taken from Google's own published value), because upstream only builds
   on Windows and Lynx builds on Linux.

README.md is the upstream text and still describes the upstream project, including its signed releases. A Lynx
bundle is not signed.

## New in 0.0.19: what the review found

The upstream changes from 0.0.18 to 0.0.19 were read before the merge (191 files). In plain words:

- 8 new patches. Seven are in Manager's default selection: Custom font, Floating tab bar, Hide interest prompts,
  Hide post buttons, Hide the Activity badge, Hide the Create group button and the HushThreads header logo. Their
  switches in the app start off, except Hide interest prompts, which starts on. The eighth, Custom launcher
  icon, is not in the default selection and redraws the launcher icon with the HushThreads artwork.
- A new settings screen (the look HushGram uses): categories on pages of their own, a risk notice card at the top
  until you tap Got it, and a bar that offers to restart Threads when a change needs it. The card says no ban
  reports were seen; that cannot be checked.
- Quick setups are gone. Every switch they set is still on its own page, and Lynx's copy of the code was removed
  with them.
- One new link, tap only: the "If your account gets suspended" help opens help.instagram.com.
- Filter comments also catches a reply that shares a link as a preview card.
- Custom font opens the system file picker and copies the chosen font file into the app's own storage. No new
  network use, no new permissions, no new exported parts, no code loaded from outside the pack.
- Suspected, not proven: the new patches that are on by default stop the whole patch run if Threads' code does not
  look the way they expect, and a few fingerprints are looser than before. Only a `--validate` run on the real
  app file settles that.
- The bundle needs patcher 2.8.2, so Manager 2.10.2 or newer and Desktop 2.6.3 or newer. It supports only
  Threads 457.0.0.57.74 (arm64-v8a build 512708508 was the reference). The signing key and the network security
  config are not touched by any upstream change.

## What was reviewed and what was not

The whole source of the pack was audited for data leaving the phone, loaded code, permissions and build
behaviour before this copy was made; the audit found no theft or hidden network use. Its report lists the
findings (F1 to F11) and the suspected start-up risks (section 5). Not reviewed: anything inside Threads itself,
and how Meta reacts to a patched app. No patched APK is shared, only the patches.

## What was tested

Everything below was done on 2026-12-09 by the scheduled check (nobody at the PC, no phone, no emulator, no
signed-in account). The evidence files are in C:/Users/thoma/Morpheapp/out/threads/lynx-0.0.19/ (local, not in
git).
- NOT validated on the app and NOT start-up tested: the Threads 457.0.0.57.74 app file is not on this PC, so
  there was no `--validate` run (nobody knows yet whether every default patch applies to that build) and no
  emulator start-up test. Signed-in screens were not tested. The static checks on a patched app (permissions,
  exported components) and the link-handling check were not done for the same reason. Until the app file is
  here, this build is only known to compile, pass its unit tests and pass the bundle check.
- Build: ./gradlew :patches:generatePatchesList :patches:buildAndroid -Pversion=0.0.19-lynx.1 --no-daemon with
  JDK 21: BUILD SUCCESSFUL in 2 min 4 s with dependency verification on (no checksum failure, nothing added to
  gradle/verification-metadata.xml by Lynx), and the bundle check passed (33 patches, all three code parts
  non-empty, unsigned). Bundle patches-0.0.19-lynx.1.mpp, 2,350,968 bytes, SHA-256
  efb95e16d8b1563250f9873c3863a0fa4bf3ac13e191edfdb1ec2ba93a497f31. The build did not change patches-list.json
  (the committed list is the generated one: version v0.0.19-lynx.1, 33 patches, no Trust entry). A plain build,
  not `--rerun-tasks`.
- Web names in the bundle (tools/bundle_hosts.py, against the published 0.0.18-lynx.1 bundle): one added,
  help.instagram.com (in extensions/threads.mpe), which is the help page that the new "If your account gets
  suspended" row opens when you tap it (`SUSPENDED_HELP_URL` in HushThreadsPreferenceFragment.java, started with
  ACTION_VIEW); none gone.
- Unit tests: extension tests on JDK 25 (`:extensions:threads:testDebugUnitTest`, 4 min 25 s): 100 classes,
  1,174 tests, 0 failed, 1 skipped (Mp4JoinTest.ffmpegReadsAndDecodesTheJoinOfRealTracks: ffmpeg is not installed
  here). Patches tests on JDK 21 (`:patches:test`, 1 min 32 s): 25 classes, 147 tests, 0 failed, 0 skipped. The
  235 fixture tests (`:patches:fixtureTest`) were not run: they need the Threads app files, which are not on this
  PC. Test review: no Lynx test was added, changed or removed in this step. The merge dropped upstream's old
  Quick setups tests together with the feature, which is gone. ReportProblemFormTest, ReportProblemTest and the
  report-a-problem test in SettingsNavigationTest still check the Lynx issue address and none became redundant,
  because upstream's 0.0.19 tests do not cover it. All of them pass.

## Known problems that are not fixed

- The pack makes the re-signed Threads accept its own signing key in place of Meta's, so it is only as private as
  the key Morphe Manager signs with (audit F1). Keep that key to yourself.
- Meta may detect a patched Threads, and the Threads account is shared with Instagram, so a ban can reach both.
- Suspected and unproven start-up risks from the audit (section 5):
  - P1-1: a failure in the first call the pack makes when Threads starts is not caught and could stop Threads at launch.
  - P1-2: two hooks every build needs are strict, so any Threads build other than 457.0.0.57.74 fails the whole patch run.
  - P1-3: "Disable analytics" sends Threads' uploads to a dead local address, which could cause endless retries.
  - P1-4: the hook at app start could be skipped on one code path.
  - P1-5: one patch picks a scratch register in a way that ignores catch handlers.

## How to build

In Git Bash, from `packs/threads` (JDK 21, Android SDK, a GitHub token with `read:packages`):

    export JAVA_HOME="C:/Users/thoma/.jdks/temurin-21.0.13" ANDROID_HOME="C:/Users/thoma/Android/Sdk"
    export GITHUB_ACTOR=xhyxfxxc GITHUB_TOKEN="$(gh auth token)"
    ./gradlew :patches:generatePatchesList :patches:buildAndroid -Pversion=0.0.19-lynx.1 --no-daemon

The bundle is written to `patches/build/release/patches-0.0.19-lynx.1.mpp`.

## How to add it to Morphe Manager

On the phone: Sources, plus, paste

    https://raw.githubusercontent.com/xhyxfxxc/lynx-patches/main/packs/threads/patches-bundle.json
