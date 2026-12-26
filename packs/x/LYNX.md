# Piko for X (Lynx build)

## What this is
Patches for the X app (Twitter, package `com.twitter.android`) in two sets: the old patches for X 12.19.1-release.0
and "NewX" for the rewritten X app (12.48.1-prod.01, 12.49.0-prod.01, 12.50.0-prod.01 and 12.53.0-prod.01). They
are Piko 3.13.0 by crimera (https://github.com/crimera/piko, commit 6cde4ac), reviewed and changed by Lynx.
Lynx version: 3.13.0-lynx.1. Piko also patches Instagram: that half was not reviewed and is not in this
pack, so this bundle patches X only.

Terms: a patch is code that runs on the PC and rewrites the app; the extension is Java code added to the
app that runs inside it; the bundle is the built .mpp file; a fingerprint is how a patch finds its place.

## Why it is here
A reviewed copy of Piko's source (GPL-3.0), built by Lynx CI from this folder, so the bundle is what was
read and not the upstream author's binary. The changes below are on top of it.

## New in 3.13.0 (against 3.12.0)
- Two new NewX patches, both selected by default in Morphe and both with their switch in the app off: "NewX: Hide
  profile Grok button" and "NewX: Native text selection menu". The second adds a `<queries>` block to the app's
  manifest (the PROCESS_TEXT text/plain intent and the package com.android.settings), so X can list the apps that
  act on selected text. Selected text leaves X only when you tap a menu item, to that app.
- The Save button of the gallery viewer now goes through "redirect native downloads" (only when a folder is chosen).
- Fixes for X 12.49.0 and 12.50.0, and support for 12.53.0-prod.01. 12.45.1, 12.46.1 and 12.47.0 are dropped.
- NewX now has 55 patches, 49 on by default (upstream's 50, minus Translator, which Lynx turns off).
- The build uses patcher 2.9.1, so the bundle needs Morphe Manager 2.12.0 or newer (on the PC, Morphe Desktop 2.8.0
  was used).
- Upstream deleted 44 test files in this release, most of them the NewX unit tests. Lynx took the deletion as is.

## What Lynx changed
1. Builds without the Instagram half: `DisableAutoScrollPatch.kt` has its own copy of a small helper
   (`twitter/utils/Utils.kt`), `DisablePlayStoreUpdates.kt` and `CheckString.kt` no longer mention Instagram.
2. Removed the translator provider "Google translator V2" (`GTranslateV2.java`). It sent the text of posts
   to ftapi.pythonanywhere.com, a private person's free hosting account. A saved setting that pointed at it
   now uses the default provider (Google). Audit F2.
3. Removed the patch "Log server response" (`ResponseLogger.java`, patch, settings, strings). Switched on, it
   wrote every server answer, direct messages and logins included, to a file in the public Download folder. F4.
4. Removed the patch "Show changelogs" (`Changelogs.java`, its patch, settings and strings, and the HTTP
   helper classes only it used). On by default, it downloaded CHANGELOG.md from the upstream author's GitHub
   branch and showed it with clickable links. Audit F3.
5. "Native reader mode" is not selected by default (`default = false`, as "Export all activities" is). Its
   code is unchanged. It loads posts from the third-party site twitter-thread.com into a web view. F1.
6. Fixed a start-up crash: one malformed saved feature flag (for example after restoring a wrong file) made
   X crash at every start. `FeatureSwitchPatch.java` and `FeatureFlagsFragment.java` skip such entries;
   `RestorePrefFragment.java` keeps only well-formed entries. Audit section 5.
7. Three fingerprints that matched more than one place: `TweetEntityPatch.kt` keeps Lynx's `matchAll` over the
   tweet text classes plus upstream's no-argument getter (seven patches depend on it); `HideFABPatch.kt` keeps the
   Lynx `custom` filter (X's own classes only) plus upstream's `returnType = "L"`; `DefaultReplySortingPatch.kt`
   uses upstream's exact class lookup `classDefBy(REPLY_SORTING_BINDER)`, so Lynx's fingerprint change has no place
   left there.
8. Added upstream's later fix "Spoof client version" (Piko commit 8d265d8, by the Piko authors): two new
   files, unchanged (from 3.12.0 on it is in upstream's own release and Lynx takes upstream's file). It fixes the "Update Required" screen in X Chat (direct messages) by reporting a newer
   app version (12.44.0-prod.01) on X Chat requests only. It shows under the category "Old patches".
9. Marked as a modified version: bundle name, source, website and author in `patches/build.gradle.kts`, a
   Lynx section at the top of `NOTICE` (Piko's text unchanged), and this file. `patches-list.json` regenerated.
10. The link `https://x.com/r/status/<id>` opened the reader mode web view even with its patch off. It now
   does so only when the patch is applied and its switch is on (`DeepLink.java`); otherwise X handles the link.
11. A link without a host crashed the custom link handler (audit F9). `HandleCustomDeepLinksPatch.java` skips it.

Changes for 3.12.0-lynx.1:
12. Builds the two crimera libraries from reviewed source (`VENDORED.md`). Upstream's build took
    `piko-patches-library` (now 0.11.0-dev.2, a pre-release) and `morphe-bytecode` 0.1.5 as prebuilt binaries from
    crimera's GitHub Packages, with the build token sent to crimera. Lynx read the source at the exact tags (both
    SAFE) and vendors it: `piko-patches-library-lib/` (tag v0.11.0-dev.2, commit 344d8d39, from
    https://github.com/piko-org/piko-patches-library, where the repository moved) and `morphe-bytecode-lib/` (tag
    v0.1.5, commit bd967b65), byte-identical to the tags except `piko-patches-library-lib/settings.gradle.kts` (its crimera
    repository block is removed). `settings.gradle.kts` has no crimera repository any more and fails the build
    with a clear message if a library folder is missing. Build plumbing the composite needed: `:patches:jar`
    depends on the jar tasks of the included builds (`patches/build.gradle.kts`; the Morphe plugin copies those
    jars into the bundle without declaring it), and the compile-only stub `extensions/newx/stub` uses compileSdk
    36 like the other extension modules (upstream says 34; platform 34 is not installed). The bundle code does not change with the
    stub setting.
13. Removed the new animalsniffer plugin (root plugin line, patches plugin, the gummy-bears signature dependency
    and the `dependsOn` wiring): a pass or fail API check at build time, nothing of it is in the bundle.
14. NewX "Crash logs": the next start after a crash no longer copies the crash report to the public Download
    folder (`NewXCrashHandler.showPendingCrash`; `exportToDownloads` and `exportWithMediaStore` deleted). The
    report is not sanitized. The private file, the toast and the notification with Share and Copy stay.
15. "NewX: Translator" is off by default (`default = false`, `unsupportedOnMount(default = false)`, as "NewX: Browse
    tweet object"). A tap on Translate sends the text of the post to translate.googleapis.com. Code unchanged;
    switch it on in Morphe Manager.
16. "NewX: Enable quality-of-life feature flags" no longer forces `grok_android_analyze_timelines_enabled` on: the
    patch description names no Grok feature. Its other flags are unchanged.
17. Removed upstream's new Instagram test (`OriginalSignersPatchTest.kt`) and excluded it in `packs/packs.json`, so
    the next sync does not bring it back.
18. New test `patches/src/test/kotlin/app/crimera/patches/lynx/LynxNewXChangesTest.kt` pins changes 14, 15 and 16.

Changes for 3.13.0-lynx.1:
19. `patches/build.gradle.kts`, `processResources`: removed upstream's dependency on
    `:extensions:instagram:generateRecommendedFlags` and the copies of `docs/mappings/recommended_flags` and of the
    material-color-utilities LICENSE. The Instagram half and `docs/` are not in this pack, so the build would fail.
    `NOTICE` is still copied into the bundle (its text is upstream's and still names those Instagram files).

## Shipped as upstream ships it (Lynx did not change these)
- "Unlock downloads" and "Unlock color customization" (NewX) make X's Premium checks answer true on the device only,
  the same kind of local switch as the old patches' Premium features. X could notice.
- "Show sensitive media" is on by default.
- Bookmark folders: "Auto-bookmark posts on X" bookmarks the post on your X account when you tap it (an account
  action, on a tap only).
- "Server error logging" is off by default, as upstream ships it.

## What was reviewed and what was not

For 3.13.0 the changes since 3.12.0 were read by three reviewers and the build files by the main session
(`_audit/piko-v3.13.0-review.md`): extensions SAFE, patches and tests SAFE WITH CHANGES (changes 7 and 19 above),
and the library update to v0.11.0-dev.2 SAFE. No new network destination, permission or exported component was
found. Reviewer notes, neither fixed: in the new text selection menu the items may act on an older selection if
Compose reuses the menu (suspected, LOW), and `EXTRA_PROCESS_TEXT_READONLY` is false in editable fields although the
result is never read (LOW). Not reviewed: the compiled X app and X's servers. The review does not list which patch
files were only searched and not read.

For 3.12.0 the changes since 3.11.1 and the two crimera libraries were read by four reviewers and re-checked by
the main session (`_audit/piko-v3.12.0-review.md`): SAFE WITH CHANGES for the extensions, the patches and the
build files (the changes are listed above), SAFE for both libraries. No text addressed to a reviewer or an AI was
found. Not reviewed: the compiled X app itself and what X's servers do with the new requests.

The X half was audited, partly by reading and partly by search (`_audit/piko-report.md` in the Morpheapp
work folder): no code found reads cookies, tokens or messages and sends them anywhere. The Instagram half
was not audited and is not here.
Instagram-only helper code inside `extensions/shared` is still in the bundle but nothing in X calls it.
The Morphe library classes inside the bundle were only scanned.

## Known problems that are not fixed
- Some phones are refused at sign-in with "use the official app" (Google Play Integrity; upstream issues
  2075, 2092, 2029). It cannot be fixed in the pack.
- The old patches support only X 12.19.1-release.0; NewX supports the four builds named at the top.
- The bundle needs patcher 2.9.1, that is Morphe Manager 2.12.0 or newer.
- Open upstream reports: #2615 (12.53.0: posts shown as removed), #2643 (a notification tap opens For You), #2660
  (bookmark export on 12.53.0), #2663 (Backspace closes the sharing-domain sheet).
- NewX crash logging (upstream #2536): the hook sits in the branch for X's isolated process on 12.48.1, so the
  handler may not install there. It fails soft.
- NewX, reported against 3.12.0 and not re-checked for 3.13.0 (upstream #2459 and #2451): links from other apps and notification taps open the Home timeline. #2460: the
  "Disable automatic timeline refresh" switch does not work. #2450: the timeline position jumps. Smaller NewX bugs:
  #2498, #2523, #2532.
- NewX feature flags: the feature switch store throws on every lookup if a restored or hand-edited backup holds a
  malformed entry. Only a malformed file does this; the in-app import checks first. Not fixed (the old patches got a
  fix for the same kind of file, change 6).
- The translator sends the text of a post to Google when you tap Translate (old patches; NewX only if you switch its
  Translator on).
- The two LOW notes on the text selection menu (see above).
- With NewX logging switched on (off by default) download diagnostics are appended to `Download/piko-download-log.txt`.
- "Import/Export login token" can copy the account's login token to the clipboard or a file when you use it.
- Several patches switch on paid (Premium) client features locally, which X could notice.
- The old patches write crash logs to the public Download folder (NewX no longer does, change 14).
- The "source label" option waits on the main thread (off by default).
- "Spoof client version" tells X Chat's servers a different app version than the real one.

## How to build

```
export JAVA_HOME="C:/Users/thoma/.jdks/temurin-21.0.13" ANDROID_HOME="C:/Users/thoma/Android/Sdk"
export GITHUB_ACTOR=xhyxfxxc GITHUB_TOKEN="$(gh auth token)"
cd packs/x
./gradlew :patches:buildAndroid -Pversion=3.13.0-lynx.1 --no-daemon
```

Output: `patches/build/libs/patches-3.13.0-lynx.1.mpp`. Optional check: `:patches:checkStringResources`. The build
needs the folders `piko-patches-library-lib` and `morphe-bytecode-lib` (see `VENDORED.md`).

Run `./gradlew clean` first when `patches/build/libs` holds an older bundle: `:patches:generatePatchesList` wrote
the list of the old 3.12.0 bundle while one was there.

Build note: during the first local build Gradle auto-installed Android SDK platform 34 (the stub `extensions/newx/stub`
asked for it). The stub now uses compileSdk 36 and the platform was deleted again, so the build needs no SDK download.

## Tests

3.13.0-lynx.1 on 2026-12-27. Bundle `patches-3.13.0-lynx.1.mpp`, sha256
`4c24c85296ce4652408d8fdb6b6556a3a0ed9d46d4c58b60e4bc52e625282f32`, built with `clean`, `--rerun-tasks
--no-build-cache` and `-Pversion=3.13.0-lynx.1` from commit 341db3bf plus the changes of this release. The
dependency tree has no crimera binary: both libraries resolve to the sibling folders.

Validate (Morphe Desktop 2.8.0, `--validate`, JDK 21, no `-f`; no SEVERE or Exception line in any log):
- Old half on 12.19.1: 71 patches applied, 0 failed, the same names as 3.12.0-lynx.1. That includes "Custom
  sharing domain" and "Legacy share links", which depend on the modern share sheet hook.
- NewX on 12.48.1: 50 applied, 0 failed (the 49 default NewX patches and "Disable Play Store updates"). With
  "NewX: Translator" switched on: 51, 0 failed.
- NewX on 12.53.0-prod.01: 50 applied, 0 failed (the same names as on 12.48.1, "NewX: Native text selection menu"
  included). With "NewX: Translator" switched on: 51, 0 failed. App file from APKMirror, checked by the D2 step.

Manifest (aapt2 `dump xmltree`; files `manifest-*.txt` in `out\x\lynx-3.13.0`):
- Old half, patched: no difference from the patched 3.12.0-lynx.1 app. Against the original 12.19.1: the 90 disabled
  icon aliases and one more link filter on `UrlInterpreterActivity`, as before.
- NewX 12.48.1, patched: against patched 3.12.0-lynx.1 the only difference is the `<queries>` block of the text
  selection menu (PROCESS_TEXT text/plain, package com.android.settings). Against the original: no permission
  added or removed; the two activities and four receivers listed for 3.12.0 (all `exported=false`, no intent
  filter) and the `<queries>` block. The Translator switch changes nothing in the manifest.

- NewX 12.53.0, patched against the original 12.53.0: no permission added or removed, and the same additions as on
  12.48.1 (two activities and four receivers, all `exported=false` without an intent filter, and the `<queries>`
  block). Compared with what 3.12.0 added to 12.48.1, only the `<queries>` block is new.

Hosts (`tools/bundle_hosts.py`, released 3.12.0-lynx.1 against this bundle): 0 added, 0 removed.

Unit tests (`out\x\lynx-3.13.0\test-*.log`), 0 failed and 0 skipped: patches 6 (3.12.0 had 124, upstream deleted the
rest), NewX extension 1, piko-patches-library-lib 74 plus 195 in its extension, morphe-bytecode-lib 19.
`extensions/shared/library` has no tests.

Emulator start-up test (`tools/emu_smoke.py`, emulator-5584 only, nothing answered on screen): old half, 12.19.1,
`VERDICT: PASS`. Original and patched app both run and show their own screen, fatal=0, anr=0, class_errors=0; the
patched app logged 4 patch lines.

NewX start-up test, 12.53.0-prod.01: `VERDICT: PASS`. Original and patched app both run and show the "See what's
happening" screen under the notification prompt, fatal=0, anr=0, class_errors=0; the patched app logged 2 patch
lines. The first attempt ended with a tool error (the emulator did not boot within 420s). Unlike 12.48.1 on
2026-12-11, this X build starts on the x86_64 emulator, so the owner rule of 2026-12-13 (publish NewX without a
start-up test) was not needed for it. 12.48.1, 12.49.0 and 12.50.0 had no start-up test in this release.

Not tested: signed-in screens of either half; NewX on 12.49.0 and 12.50.0.

## How to add it to Morphe Manager

On the phone: Sources, plus, paste
`https://raw.githubusercontent.com/xhyxfxxc/lynx-patches/main/packs/x/patches-bundle.json`
