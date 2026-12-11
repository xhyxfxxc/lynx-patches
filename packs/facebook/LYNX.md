# Hushfacebook (Lynx build)

## Status

Released on 2026-12-11 as 0.27.0-lynx.1 (prepared on 2026-12-09 by the scheduled check), on the owner's decision of
that day: "automatically adapt to the latest versions going forward and publish them whenever you can; but note if
there are any cons." It replaces the published 0.25.0-lynx.1 (2026-11-28); 0.26.0-lynx.1 was never published. The
open question on the default-on patch "Pick the app icon" (unchanged in 0.27.0, see "New in 0.26.0") is settled: it
ships as upstream ships it, on by default; its six launcher aliases stay switched off until you pick an icon.

Needs Morphe Manager 2.10.2 or newer (patcher 2.8.2; Morphe Desktop 2.6.3 or newer on a PC) and Facebook
589.0.0.103.55 (arm64-v8a build 707827137; upstream also declares the 32-bit build 707827136, not tested by Lynx).
Facebook 588 and older are no longer supported.

The Facebook 589.0.0.103.55 arm64-v8a app file (build 707827137, APKMirror) was fetched on 2026-12-11. The bundle then
passed `--validate` on it (127 of 127 default patches applied) and the emulator start-up test (see "What was tested").
The link-handling comparison of the 589 manifest is still left for the owner's session (see "What Lynx changed",
item 7).

## What this is

Patches for the Facebook app (`com.facebook.katana`) for use with Morphe. They fit one build only: Facebook
589.0.0.103.55, arm64-v8a build 707827137. Upstream also declares the 32-bit build 707827136 (not tested by Lynx).
Facebook 588 (the build of 0.25.0 and 0.26.0) is no longer supported, nor are other builds or older versions.
Upstream is Hushfacebook 0.27.0 by SysAdminDoc (https://github.com/SysAdminDoc/HushFacebook), commit 382ed32; the Lynx
version is 0.27.0-lynx.1. It needs Morphe Manager 2.10.2 or newer (Morphe Desktop 2.6.3 or newer on a PC): the patcher
moved from 2.6.0 to 2.8.2. Terms: a "patch" rewrites the app on a PC before it is installed; the "extension" is Java
code the patches add, which then runs inside the app; the "bundle" (`.mpp`) is the finished pack that Morphe applies.

## Why it is here

A reviewed copy of the upstream source. Lynx CI builds the bundle from this folder and publishes it as its own Morphe
source, so it is built from exactly this code, not from upstream's own file.

## What Lynx changed

1. "Report a problem" and "Source code and issues" point at Lynx, not at the upstream author's repository. Report a
   problem opens a new issue at https://github.com/xhyxfxxc/lynx-patches/issues/new (versions, phone model and the
   switches that are on go in as text); the settings "source" link opens
   https://github.com/xhyxfxxc/lynx-patches/tree/main/packs/facebook. Ko-fi and the release check (off by default,
   reads the upstream author's releases) are unchanged. Files: `HushfacebookPreferenceFragment.java`,
   `ReportProblemForm.java` and the five tests that pinned the old addresses (two conflicted in the 0.27.0 merge).
2. Marked as a modified version, as the GPL asks: the bundle's name, source, website and author in
   `patches/build.gradle.kts` (shown by Morphe Manager) and a Lynx section at the top of `NOTICE` (it names upstream
   0.27.0; upstream's text below it is unchanged and shown in the app under Licenses).
3. Build fix: `gradle/verification-metadata.xml` had no checksum for small metadata files the build downloads
   (junit-bom 5.14.4, Bouncy Castle BOM 1.85, Guava 33.8.0 parent; none is in the bundle). Each was added only
   after matching the file with the SHA-256 Maven Central shows.
4. Build fix: `helper/build.gradle.kts` read every dot-separated part of the version as a number, so a suffix such
   as 0.27.0-lynx.1 stopped the build. It now reads only the part before the dash.
5. Hush Unpacker (`helper/`, only for the Android 9 and 10 build of Facebook) is not published by Lynx: its source
   stays, its APK is not built (that needs `helper/keystore.properties`, which does not exist here).
6. Build fix: the dependency checksum list also accepts the Linux build of the Android resource tool aapt2 (Google's
   own published checksum), because upstream builds only on Windows and Lynx builds on Linux.
7. Help (2026-11-26, owner request; docs only, not in the bundle): `docs/help.md`, entry "Facebook links from other
   apps don't open in Facebook", has a part on moving only Facebook's addresses with adb (`pm set-app-links`: denied
   on the Meta app that holds them, approved on Facebook). Checked on a Galaxy S26 Ultra with Facebook 588. The check
   against the 589 manifest (`packs/PROCESS.md`, "Link handling of the Meta packs") is not done: the 589 file is on
   the Lynx PC since 2026-12-11, and an unattended run leaves that comparison to the owner's session.
8. Tests (2026-11-28, owner rule: remove redundant tests, add needed ones; not in the bundle):
   `ShareToChatsDeclarationTest.kt` (new) pins that the share screen ships exported but switched off, with only the
   photo, video and text share filters; `ReportProblemFormTest.java` keeps only its two address pins. The 0.27.0 merge
   had two test conflicts, resolved by hand: `SettingsL10nTest` keeps the Lynx URL and takes upstream's new colour
   hints; `SettingsNavigationTest` keeps the Lynx javadoc and drops the unused `offOnScreen` helper, which only
   upstream's deleted Quick setups tests called.

## New in 0.27.0: what the review found

Reviewed 2026-12-09 (no critical or high finding). No patch was added or removed and no default changed:
1. Still 132 patches, 127 on by default. About 32 new switches, nearly all off. Two new ones are ON and only change
   the settings screen layout (an "own page" category; descriptions moved behind an info button).
2. "Quick setups" was removed. "Restart after a setting change" now stops Facebook's own crash reporter first.
3. Picking a Hushfacebook icon now switches Facebook's own alternate icons off.
4. Chats stay in Facebook when a Messenger signed with the same key is installed ("Open chats in Messenger" is off;
   when on, it can start Meta's Messenger with the chat link and drops Facebook's own sign-in handoff).
5. "Copy feed photos" (new, off): holding a feed photo copies it; only https addresses on Meta's image servers
   (fbcdn.net) are fetched.
6. No new network destination, permission or manifest edit in the source (checked on the patched app on 2026-12-11:
   the 105 permission lines are the same as in the 0.25.0 and 0.26.0 patched apps, see "What was tested"). The new
   "Icon picture" reader parses only a file you choose.

Open: (a) upstream issue 612 (restart shows "isn't responding") is still reported on 0.27.0; it is fixed in upstream
main after the tag (08dce2f5), not here. (b) The reviewer suspected that some new 589 anchors hard-fail inside
default-on patches (motion sensors in HoldAnalyticsUploads, MetaUpsellAnchors Forum, FullHeightComments,
StoryViewerCleanup, CommentSheetOptions, KeepProgressBar). Settled on 2026-12-11: `--validate` on the 589 file applied
all 127 default patches and failed none.
Reviewer notes, all LOW: the FamilySignatureTrust debug log prints 12-hex digest prefixes of signers (trust set
unchanged); two off-by-default switches (motion sensor rerouting, light tab bar in dark mode) have small edge cases;
the AMOLED theme (off) has a colour problem on 32-bit Manager (issue 685).

## New in 0.26.0 (still true)

Four new patches, all on by default (132 patches, 127 on; 0.25.0 had 128 and 123):
- "Pick the app icon" adds 6 launcher aliases (`com.facebook.katana.LoginActivity.hushfacebook_*`), copies of
  Facebook's own launcher entry (MAIN/LAUNCHER filter, exported, switched off): none shows up and nothing changes
  until you pick a Hushfacebook icon. It also routes Facebook's launcher-switching calls through the pack. If you pick
  an icon and later patch again WITHOUT this patch, pick "As patched" first (suspicion, not tested). This is the open
  question that "Status" now records as settled.
- "Save files to Downloads" (the only new switch that is ON) saves a file opened from a post in the public Download
  folder. "Search inside profiles" and "Friends no longer on your list" (keeps friends' names and ids in Facebook's
  private storage) are off. The settings export and import screen `SettingsFileActivity` is not exported.
- Reviewer notes, all LOW: with Debug logging on, the Friends list toast (friend names) goes to the log buffer;
  "Open chats in Messenger" (off) hands chat links to any app named like Messenger when Meta's app is absent.
- From 0.25.0: "Share to Facebook chats" (on) adds an exported share screen declared disabled, which does nothing
  until the switch of the same name (off) is on; then any app can hand it photos, videos or text (no item limit, no
  check that the sender granted read access). "Chat background" (on) saves the last opened chat's name in Facebook's
  private settings. The crash file is on (Download/Hushfacebook, 5 files, personal details removed).

## What was reviewed and what was not

The 0.26.0 to 0.27.0 update was reviewed before it was committed (`upstream-src/_audit/hushfacebook-v0.27.0-review.md`,
local, not in git): 751 files (+52,988 / -8,229), three read-only reviewers and the main session. Build files changed
only in versions and checksums (patcher 2.6.0 to 2.8.2, Manager floor 2.10.2, smali and ARSCLib commits). A search of
the 17,511 added extension lines for network, socket, WebView, class loading, crypto and cookie code found nothing
new. The 589 anchors and the patched manifest were checked on 2026-12-11 (see "What was tested"). Earlier: `hushfacebook-v0.26.0-review.md`
and the first audit, `hushfacebook-report.md`, in the same folder.

## What was tested (0.27.0-lynx.1, 2026-12-09 and 2026-12-11)

Run unattended on the Lynx PC (no phone, no signed-in account; the emulator on 2026-12-11); logs in
`C:\Users\thoma\Morpheapp\out\facebook\lynx-0.27.0\` (local, not in git). The items from "Build" to "Test review"
below are from 2026-12-09, the five items right here from 2026-12-11.
- App file (2026-12-11, fetched from APKMirror): `com.facebook.katana_589.0.0.103.55-707827137_2dpi_d4003b23b2fd12c9f0dcc448edaee396_apkmirror.com.apkm`,
  137,654,359 bytes, SHA-256 b984a6b1d545c26f43f8bba0ab33d84ccdd1cb0573277ccf4e542ae3cfc14788 (equal to the value
  APKMirror shows), kept in C:\Users\thoma\Morpheapp\apks\com.facebook.katana\589.0.0.103.55\. Package
  com.facebook.katana, versionName 589.0.0.103.55, versionCode 707827137, arm64-v8a. The base APK and both split APKs
  verify with apksigner and show the same signers as Facebook 588: e3f9e1e0cf99...0fdc1 (Android 7 to 12) and the
  rotated 911d604446...12d27 (Android 13 and newer).
- Validate (`--validate`, Morphe Desktop 2.6.3, patcher 2.8.2): success, 127 patches applied, 0 failed, no SEVERE or
  exception line; the 5 patches that are off by default were skipped. Against 0.26.0 (127 applied on Facebook 588):
  the same 127, no new, none gone. Against 0.25.0 (123 applied): the 4 new patches of 0.26.0 ("Friends no longer on
  your list", "Pick the app icon", "Save files to Downloads", "Search inside profiles"), none gone. One notice, not
  an error: "Hide suggested and promoted posts" found 9 of 15 suggested feed unit classes (6 left Facebook before
  589, expected) and went on. The patched APK is 160,451,682 bytes.
- Patched manifest (`aapt2`, lists in `manifest-*.txt`): the 105 permission lines are identical to the 0.25.0 and
  0.26.0 patched apps. Exported components against 0.26.0: only +FacebookVpcEntryActivity (exported, switched off,
  VIEW for https://familycenter.meta.com/approval/confirm_info_proto/*), which is new in Facebook 589 itself and is
  in the original base.apk. Against 0.25.0 also the 6 `LoginActivity.hushfacebook_*` launcher aliases (exported,
  switched off) and the not exported `SettingsFileActivity`, both from upstream 0.26.0. Nothing is gone. Facebook 589
  also added 11 more components that are not exported. The link-handling check is not done (see "What Lynx changed",
  item 7).
- Emulator start-up test (`tools/emu_smoke.py`, emulator-5584, no phone): VERDICT PASS (exit 0). Original and
  patched both stay on `FbExperimentalLoggedOutBloksActivity` with 0 fatal, 0 ANR and 0 class errors; the patched
  app logged 7 lines with the patch tags, the original none.
- Fixture tests (`:patches:fixtureTest`, JDK 21, with the 589 file copied as `facebook-589.0.0.103.55-arm64-v8a.apkm`
  in the fixture folder, because the tests find a build by that name): 798 run, 732 passed, 65 failed, 1 skipped
  (the same Android 9 refusal test as before). All 65 failures are the missing 32-bit build 707827136, none a
  fingerprint or patch failure on the arm64 file: 52 "an ABI went unchecked" (expected arm64-v8a and armeabi-v7a,
  was arm64-v8a only), 11 `MaterialYouTokenFixtureTest` "one fixture for each declared build" (expected 2, was 1), 1
  `PushDiagnosticsFixtureTest` ("armeabi-v7a fixture missing") and 1 `AppCompatibilitiesMatchFixturesTest` ("one
  retained fixture", expected 2, was 1). The 0.25.0 run had 58 failures in the same four groups; the 7 extra are
  tests that arrived in 0.26.0 and 0.27.0. `ShareToChatsManifestTest` (upstream's, reads a real Facebook file) ran
  and passed.
- Build: succeeded with Gradle dependency verification on (no checksum added). `patches-0.27.0-lynx.1.mpp`,
  11,373,081 bytes, SHA-256 c1aff19ffd0ced3ed13dd8877b37c7e97e2e7a4ed6c78b7c0fcfaacacbc682b0. The build rewrote the
  version line of the tracked `patches-list.json`; it was restored and is not committed.
- Hosts (`tools/bundle_hosts.py`, against the published 0.25.0-lynx.1 bundle): 3 added, 0 removed: `apache.org`,
  `javax.xml.xmlconstants`, `xml.org`, all in `SvgVectorKt.class`. They are names of XML parser safety settings
  (secure processing, no external entities or DTDs) used when you pick an icon picture, not network addresses.
  Against the 0.26.0 bundle: the same 3 added, the earlier `d.be` text gone.
- Patch tests (JDK 21, `:patches:test`): 1,906 run (1,108 in `test`, 798 in `fixtureTest`), 0 failed, 611 skipped
  (the fixture tests, which skipped on 2026-12-09 for want of Facebook files; 0.26.0: 1,846 run, 580 skipped). No
  589 fingerprint was checked then; the validate and fixture items above did that on 2026-12-11.
- Extension tests (JDK 25, temurin-25.0.5.1, 12 minutes): 6,901 run, 42 failed, 0 skipped. All 42 are the known
  Windows failures under "Known problems"; none is new. `ReelBatchTest.aFullQueueTakesOnlyWhatFitsAndTheRestJoinLater`
  passed this time. The names are in `test-extensions-jdk25-failures.txt` beside the log.
- Test review: upstream deleted `QuickSetupsTest` and `QuickSetupKeysTest` with Quick setups (not Lynx tests) and
  added 30 new test files; none covers the two Lynx tests, which pass: `ShareToChatsDeclarationTest` (upstream's
  `ShareToChatsManifestTest` reads a real Facebook file: it could not run on 2026-12-09 and passed on 2026-12-11)
  and `ReportProblemFormTest`. Nothing was deleted.

Not tested: signed-in screens, any new switch, a phone, an upgrade over an installed 0.25.0 build.

## Upstream documentation that does not apply to this build

The upstream README, docs and CONTRIBUTING still point at upstream's own source and releases. For this build: add the
Lynx source (below), report at https://github.com/xhyxfxxc/lynx-patches/issues, and there is no Hush Unpacker. Ignore
README.md lines 4, 12-13, 25, 27, 35 (badge, Ko-fi, upstream release and add-source links), 118 (Discussions), 149
(the release check reads upstream releases), 164 and 175-179 (Hush Unpacker, upstream checksums), docs/help.md lines
3, 13, 55, 135, and CONTRIBUTING.md (upstream tracker and release steps). Line numbers checked 2026-12-09: unchanged.

## Known problems that are not fixed

- Unit tests that fail on the Windows PC Lynx builds on (checked 2026-12-09, `:extensions:facebook:testDebugUnitTest`,
  JDK 25, 6,901 tests): FontFilePreferenceTest 13 (one is unstable), OwnFontFileTest 8, PushStateStoreTest 6,
  JavaCrashReportTest 6, OwnEmojiTest 3, SaveFailureCauseTest 2, MediaSaveTest 1, HeaderTextTest 1, DashJoinTest 1,
  ClearLogBufferPreferenceTest 1 (41 fail on JDK 21 too; the four Mp4JoinTest tests fail on JDK 21 only). All are file
  operations: Windows refuses to rename a file that is still open or mapped, a second `android.util.AtomicFile`
  write does not land, work files cannot be deleted. Not bugs on Android. A failure not on this list is new.
- `ReelBatchTest.aFullQueueTakesOnlyWhatFitsAndTheRestJoinLater` (timing test) failed once in the 0.26.0 full run,
  passed alone and in the 0.27.0 run: unstable. If it fails again in a full run, look at it first.
- Open upstream issues on 0.27.0, none a confirmed P0, none reproduced by Lynx (no signed-in test): 612, 685 (see
  above), 686, 688, 698, 702 and 703 (cosmetic or feature gaps), 664 (a login error, not version specific, not
  reproduced). Reported against 0.26.0 and earlier, not re-checked: 648 (Double tap to skip does not skip forward on
  Reels), 614, 551, 552, 528 (a crash at launch with Android 17; the pack pauses itself after three crashes in a
  minute), 505.
- Sign-in can loop on accounts that have a passkey (upstream issue 273): remove the passkey in Accounts Center, sign
  in, then add it again.
- The re-signed Facebook accepts its own signing key in place of Meta's for the Meta apps on the phone, so it is
  only as private as the key Morphe Manager signs with. Keep that key private.

## How to build

In Git Bash, from this folder (needs JDK 21, the Android SDK and a GitHub token that can read packages):

    export JAVA_HOME="C:/Users/thoma/.jdks/temurin-21.0.13" ANDROID_HOME="C:/Users/thoma/Android/Sdk"
    export GITHUB_ACTOR=xhyxfxxc GITHUB_TOKEN="$(gh auth token)"
    ./gradlew :patches:generatePatchesList :patches:buildAndroid -Pversion=0.27.0-lynx.1 --no-daemon

The bundle is `patches/build/release/patches-0.27.0-lynx.1.mpp` (unsigned; the copy in `patches/build/libs` is an
intermediate file). Built inside the Lynx repository it says its source state is "unknown". The build also changes the
version line of the tracked `patches-list.json`; restore it with `git checkout -- patches-list.json`.

## How to add it to Morphe Manager

On the phone: Sources, plus, paste

    https://raw.githubusercontent.com/xhyxfxxc/lynx-patches/main/packs/facebook/patches-bundle.json
