# Hushfacebook (Lynx build)

## Status

Prepared on 2026-12-03 by the scheduled check as 0.26.0-lynx.1 and NOT published. The published version stays
0.25.0-lynx.1 (released 2026-11-28; the one before it is 0.24.0-lynx.1). It waits for the owner's decision on the
new default-on patch "Pick the app icon" (see "New in 0.26.0" below): it adds 6 launcher aliases to the patched app.
They are exported like Facebook's own launcher entries but switched off until an icon is picked. The choice is to
publish as upstream ships it, or to have Lynx turn that patch off by default (one changed default, which would be
a new Lynx change with its own test). Nothing else is open: the update was reviewed, built and checked (see
"What was tested").

## What this is

Patches for the Facebook app (package `com.facebook.katana`), made for use with Morphe. They fit one Facebook
build only: 588.0.0.42.55, build 707615136 (the arm64-v8a bundle on APKMirror; this is the same build as for
0.25.0). The 32-bit build 707615135 was not tested by Lynx; other builds of 588 and all older versions are not
supported. Upstream is Hushfacebook 0.26.0 by SysAdminDoc (https://github.com/SysAdminDoc/HushFacebook), commit
f17750c. The Lynx version is 0.26.0-lynx.1 (prepared, not published). It needs Morphe Manager 2.8.0 or newer
(Morphe Desktop 2.4.0 or newer on a PC) because the patcher moved from 2.5.0 to 2.6.0.
Terms: a "patch" rewrites the Facebook app on a PC before it is installed; the "extension" is Java code the patches
add that then runs inside the app; the "bundle" (a `.mpp` file) is the finished pack that Morphe applies.

## Why it is here

A reviewed copy of the upstream source (see "What was reviewed" below). Lynx CI builds the bundle from this folder
and publishes it as its own Morphe source, so it is built from exactly this code, not from upstream's own file.

## What Lynx changed

1. "Report a problem" and "Source code and issues" point at Lynx. Report a problem opens a new issue at
   https://github.com/xhyxfxxc/lynx-patches/issues/new (versions, phone model and the switches that are on are
   filled in as the text, because Lynx's bug form has no fields for this pack), and the settings "source" link
   opens https://github.com/xhyxfxxc/lynx-patches/tree/main/packs/facebook. Before, both went to the upstream
   author's repository. The Ko-fi link and the release check are unchanged (the check is off by default and still
   reads the upstream author's releases). Files: `HushfacebookPreferenceFragment.java` and `ReportProblemForm.java`
   (extension, settings folder), and the five tests that pinned the old addresses. The 0.26.0 merge had no
   conflict.
2. Marked as a modified version, as the GPL asks: the bundle's name, source, website and author in
   `patches/build.gradle.kts` (this is what Morphe Manager shows), and a Lynx section at the top of `NOTICE`
   (it names upstream 0.26.0; the upstream text below it is unchanged and shown in the app under Licenses).
3. Build fix: `gradle/verification-metadata.xml` had no checksum for some small metadata files the build downloads
   (junit-bom 5.14.4, the Bouncy Castle BOM 1.85 and the parent file of Guava 33.8.0; none is in the bundle), so
   the build stopped on this PC. Each was added only after matching the file with the SHA-256 Maven Central shows.
4. Build fix: `helper/build.gradle.kts` read every dot-separated part of the version as a number, so a suffix such
   as 0.26.0-lynx.1 stopped the whole build. It now reads only the part before the dash.
5. Hush Unpacker (the `helper/` app, only for the Android 9 and 10 build of Facebook) is not published by Lynx:
   its source is left where it is, its APK is not built or shipped (the bundle build only builds it when
   `helper/keystore.properties` exists, which it does not here).
6. Build fix: the dependency checksum list now also accepts the Linux build of the Android resource tool aapt2
   (checksum from Google's own published value), because upstream only builds on Windows and Lynx builds on Linux.
7. Help (2026-11-26, owner request; docs only, not in the bundle): `docs/help.md`, entry "Facebook links from other
   apps don't open in Facebook", has a new part on moving only Facebook's addresses with adb (`pm set-app-links`:
   denied on the Meta app that holds them, approved on Facebook), with the m.me exception and how to undo it.
   Checked on the owner's Galaxy S26 Ultra (Android 17, Facebook 588). On an upgrade, check it against the new
   build's manifest (`packs/PROCESS.md`, "Link handling of the Meta packs"). Still in place after the 0.26.0 merge;
   the 0.26.0 patched manifest was compared with the 0.25.0 one on 2026-12-03 and no link filter, host or
   autoVerify entry changed.
8. Tests (2026-11-28, owner rule: remove redundant tests, add needed ones; tests are not in the bundle):
   `ShareToChatsDeclarationTest.kt` (new) pins that the share screen ships exported but switched off, with only the
   photo, video and text share filters; `ReportProblemFormTest.java` keeps only its two address pins, because the
   rest repeated `SettingsNavigationTest`. Checked again for 0.26.0: upstream's new tests do not cover either, so
   both stay.

## New in 0.26.0: what the review found

Nothing of upstream's was removed. Worth knowing before you install:
1. 132 patches, 127 on by default (was 128 and 123). Four new patches, all on by default:
   - "Pick the app icon": adds 6 launcher aliases (`com.facebook.katana.LoginActivity.hushfacebook_*`) to the
     patched app. Each is a copy of Facebook's own launcher entry (a MAIN/LAUNCHER filter, exported, and switched
     off), so none shows up and nothing changes until you pick a Hushfacebook icon in its settings. It also routes
     Facebook's own launcher-switching calls through the pack, which lets them through unless a Hushfacebook icon is
     picked. It is not the paid-icon unlock that upstream removed in 0.25.0: only its own aliases are switched. If
     you pick an icon and later patch again WITHOUT this patch, pick "As patched" first, or the launcher icon may
     disappear (reviewer's suspicion, not tested). This is the one open question, see "Status".
   - "Save files to Downloads" (the only new switch that is ON): a file you open from a post is saved in the public
     Download folder under its cleaned file name. It is Facebook's own download request, with no new permission.
   - "Search inside profiles" (switch off) and "Friends no longer on your list" (switch off). The second keeps a
     local list of your friends' names and ids in Facebook's private storage; it is never exported and nothing
     leaves the phone.
2. 39 new settings, 0 removed, no default changed.
3. A new screen, `SettingsFileActivity`, for settings export and import. It is not exported and uses Android's
   system file picker.
4. Changes with no switch: calls from Facebook's chats stay on Facebook's own call screen; "restart after a setting
   change" now ends the process in a different way; the comments of ad reels open in the split screen; the settings
   export now includes Chat background and the number rows. French was added as a language.
5. No new network destination and no new Android permission (checked on the patched app, see "What was tested").
   The new components are the 6 launcher aliases of point 1 and the screen of point 3.
6. Reviewer notes, all LOW: with Debug logging on, the text of the Friends list toast (it holds friend names) goes
   to the log buffer; "Open chats in Messenger" (off by default) hands chat links to any app whose name looks like
   Messenger when Meta's app is absent.
7. Still true from 0.25.0: "Share to Facebook chats" (on by default) adds an exported share screen that is declared
   disabled and does nothing until the switch of the same name is turned on (it is off by default); when it is on, any
   app can hand it photos, videos or text, with two weak points (no limit on the number of items, no check that the
   sender granted read access). "Chat background" (on by default) saves the name of the last opened chat in
   Facebook's private settings, on the phone only and not in a settings export. The In-app proxy row is blank by
   default and does nothing while blank; the crash file is on by default (Download/Hushfacebook, at most 5 files,
   personal details removed); the switches that act for you ("Next reel in background", "Translate every comment",
   "Save all videos") are off by default.

## What was reviewed and what was not

The 0.25.0 to 0.26.0 update was reviewed before it was committed: `upstream-src/_audit/hushfacebook-v0.26.0-review.md`
(local, not in git; verdict: no critical or high finding, not clean for an unattended publish because of the six
new launcher aliases). 362 files changed (+51,358 / -2,895 lines). Three read-only reviewers (extension, patches,
tests/scripts/docs/issues) and the main session read it. The build files changed only in version numbers: the
patcher 2.5.0 to 2.6.0, Manager floor 2.7.0 to 2.8.0, the smali and ARSCLib commits and their checksums (five
components; the checksums equal the Instagram pack's for the same files). A search of the 11,647 added extension
lines for network, socket, WebView, class loading, crypto and broadcast code found only one hit: the download
request of "Save files to Downloads". The main session read lines 135 to 166 of `PickAppIconPatch.kt`, where the
aliases are added. The reviewer's worry that new patch anchors could fail hard is answered by the validation below
(all 127 default patches applied). Two suspicions of the review were not tested: an `IndexFirst` edge case with a
zero-size movie box, and the re-patching case of point 1. The first audit of the whole pack is
`hushfacebook-report.md` in the same folder.

## What was tested (0.26.0-lynx.1, 2026-12-03)

Run on the Lynx PC against the original Facebook 588.0.0.42.55 (build 707615136). Logs and files are in
`C:\Users\thoma\Morpheapp\out\facebook\lynx-0.26.0\` (local, not in git).

- Build: succeeded with Gradle dependency verification on (no checksum was added). Bundle
  `patches-0.26.0-lynx.1.mpp`, 10,607,191 bytes, SHA-256
  4d67b97f7380ad008bd69805f952a817abaa0d08f18762fae46815744a538a74. The build rewrote the version line of the
  tracked `patches-list.json`; it was restored and is not committed.
- Morphe Desktop 2.4.0 with `--validate`: default set 127 applied, 0 failed, no warning (132 patches, 5 off by
  default). With the two off-by-default theme patches ("AMOLED black theme", "Material You theme") on too: 129
  applied, 0 failed. The applied list differs from 0.25.0's only by the four new patches; none is missing. This
  proves the patches fit this build, not that every feature works on a phone.
- Manifest of the patched app, compared with the 0.25.0-lynx.1 patched app: exactly 7 additions, the activity
  `app.morphe.extension.facebook.settings.SettingsFileActivity` (`exported="false"`, no intent filter) and the 6
  activity aliases `com.facebook.katana.LoginActivity.hushfacebook_*` (`hushfacebook_black_on_white`,
  `hushfacebook_facebook`, `hushfacebook_hushfacebook`, `hushfacebook_hushfacebook_black_on_white`,
  `hushfacebook_hushfacebook_white_on_black`, `hushfacebook_white_on_black`), each `exported="true"`,
  `enabled="false"`, target `FbMainTabActivity`, one MAIN/LAUNCHER filter, no permission attribute. No Android
  permission was added or removed, no service, receiver or provider changed.
- Hosts in the bundle (`tools/bundle_hosts.py`, against the published 0.25.0-lynx.1 bundle): 1 "added", the text
  `d.be`, which is only a few bytes inside compiled code (`q@d.Be`), not a host; 0 removed. No URL host was added.
- Patch tests (JDK 21): 1,846 run (1,081 in `:patches:test` and 765 in `fixtureTest`), 0 failed, 580 skipped (the fixture tests, which
  need a folder of Facebook files that `:patches:test` does not have). 0.25.0 was 1,758 run, 539 skipped.
- Fixture tests (`:patches:fixtureTest`, with only the arm64-v8a file of Facebook 588.0.0.42.55 in
  `C:\Users\thoma\Morpheapp\fixtures\facebook`; the armeabi-v7a and Android 9 files are not on this PC): 765 run,
  704 passed, 60 failed, 1 skipped. All 60 failures are checks that every declared build was seen, so they are
  about the missing files, not about the arm64 build: 47 "an ABI went unchecked" (45 in 0.25.0; the two more are
  `ReelHashtagsFixtureTest` and the footer-story test of `ReelPostDateFixtureTest`), 11 "one fixture for each
  declared build", 1 "one retained fixture for each declared build" and 1 "armeabi-v7a fixture missing". No
  fingerprint or patch check failed on the arm64 build. Log: `test-fixtures.log`, groups in
  `test-fixtures-failure-groups.txt`.
- Extension tests (JDK 25, temurin-25.0.5.1): 6,557 run, 43 failed. 42 are the known Windows failures listed
  under "Known problems" (including the unstable FontFilePreferenceTest.aFullWorkerQueueLeavesTheRowsUsable);
  the one more is `ReelBatchTest.aFullQueueTakesOnlyWhatFitsAndTheRestJoinLater` (see "Known problems").
  Log: `test-extensions-jdk25.log`.
- Emulator start-up test (`tools/emu_smoke.py`, Android emulator, no sign-in): PASS. The original and the patched
  app both come up on the logged-out welcome screen ("Join Facebook", "Get started", "I already have a profile");
  no crash, no ANR, no class errors; the patched app logs 7 lines from the Hushfacebook code at start.

Not tested: anything signed in (feed, Reels, stories), the new switches (none was turned on), picking an icon,
the Friends list, Save files to Downloads, any phone, and an upgrade over an installed 0.25.0 build.

## Upstream documentation that does not apply to this build

The upstream README, docs and CONTRIBUTING still point at upstream's own source and releases. For this build: add
the Lynx source (below), report at https://github.com/xhyxfxxc/lynx-patches/issues, and there is no Hush Unpacker.
Ignore README.md lines 4, 12-13, 25, 27, 35 (badge, Ko-fi, upstream release and add-source links), 118 (upstream
Discussions and forms), 149 (the release check reads upstream releases), 164 and 175-179 (Hush Unpacker, upstream
checksums), docs/help.md lines 3, 13, 55, 135, and CONTRIBUTING.md (upstream tracker and release steps). Line
numbers checked again on 2026-12-03: unchanged.

## Known problems that are not fixed

- Unit tests that fail on the Windows PC Lynx builds on (checked 2026-12-03,
  `:extensions:facebook:testDebugUnitTest`, 6,557 tests, JDK 25). 41 fail on JDK 21 and JDK 25 alike (as measured
  for 0.25.0): FontFilePreferenceTest 12, OwnFontFileTest 8, PushStateStoreTest 6, JavaCrashReportTest 6,
  OwnEmojiTest 3, SaveFailureCauseTest 2, MediaSaveTest 1, HeaderTextTest 1, DashJoinTest 1,
  ClearLogBufferPreferenceTest 1. FontFilePreferenceTest.aFullWorkerQueueLeavesTheRowsUsable fails on JDK 25 and
  is unstable. The four Mp4JoinTest tests fail on JDK 21 and pass on JDK 25. All are file operations: the font
  tests get `FontFile$Refused: FileSystemException` from the atomic move in `FontFile.moveIn` right after a typeface
  loaded the file, because Windows refuses to rename a file that is still open or mapped, while Android allows it.
  Other tests fail because a second write through `android.util.AtomicFile` does not land, or because work files
  cannot be deleted. They are not bugs on Android phones. Moving Java's temp folder out of AppData\Local (TMP, TEMP,
  `-Djava.io.tmpdir`) changed nothing; antivirus settings were not tried and are not to be changed. A build
  session compares its failures with this list: a failure that is not on it is new and is reported.
- New in the 0.26.0 test run, not on the list above: `ReelBatchTest.aFullQueueTakesOnlyWhatFitsAndTheRestJoinLater`
  (`ReelBatchTest.java` line 287, expected held, next, after but got held, next) failed once in the full JDK 25
  run. It is a timing test (reels join a download queue from worker threads) and neither `ReelBatch.java`,
  `ReelQueue.java` nor the test changed in 0.26.0. It passed on its own three times on JDK 25 and once on JDK 21,
  and in a run of the whole `download` test package (767 tests, only the 4 known failures), so it is treated as
  unstable, not as a bug. If it fails again in a full run, look at it first.
- Open upstream issues on 0.26.0, none a confirmed P0: 612 (restart after a setting change can show "isn't
  responding"; fixed in upstream main after the release), 648 (the default-on "Double tap to skip" does not skip
  forward on the Reels tab and on profile Reels; fixed in upstream main), 614 (Open chats in Messenger with
  HushMessenger, off by default), cosmetic 631, 632, 640, 642, 646 and 649. Issue 586 (comment sheet sizes) was
  reopened. None was reproduced by Lynx (no signed-in test).
- Reported against 0.24.0 and earlier, not re-checked for 0.25.0 or 0.26.0: issue 551 (on Reels the layout sits too
  low on a Galaxy S26 Ultra with Android 17; Lynx did not see it on a Galaxy S25 Ultra), issue 552 (video stories
  can freeze, the seek bar sits low, reel captions break when "Keep progress bar" and "Keep the tab bar on reels"
  are both on), issue 528 (a crash at launch with Android 17, cause unknown; the pack pauses itself after three
  crashes in a minute), issue 505 (double seek bar). Battery drain (issue 548) should be fixed by the 0.25.0 "Video
  buffer" change; Lynx did not measure it.
- Sign-in can loop on accounts that have a passkey (upstream issue 273, closed with a workaround): remove the
  passkey in Accounts Center, sign in, then add it again.
- The re-signed Facebook accepts its own signing key in place of Meta's for the Meta apps on the phone, so it is
  only as private as the key Morphe Manager signs with. Keep that key private.

## How to build

In Git Bash, from this folder (needs JDK 21, the Android SDK and a GitHub token that can read packages):

    export JAVA_HOME="C:/Users/thoma/.jdks/temurin-21.0.13" ANDROID_HOME="C:/Users/thoma/Android/Sdk"
    export GITHUB_ACTOR=xhyxfxxc GITHUB_TOKEN="$(gh auth token)"
    ./gradlew :patches:generatePatchesList :patches:buildAndroid -Pversion=0.26.0-lynx.1 --no-daemon

The finished bundle is `patches/build/release/patches-0.26.0-lynx.1.mpp` (the copy in `patches/build/libs` is
an intermediate file). It is unsigned. Built inside the Lynx repository the bundle says its source state is
"unknown", because the identity check only trusts a repository whose root is this folder. The build also changes
the version line of the tracked `patches-list.json`; restore it with `git checkout -- patches-list.json`.

## How to add it to Morphe Manager

On the phone: Sources, plus, paste

    https://raw.githubusercontent.com/xhyxfxxc/lynx-patches/main/packs/facebook/patches-bundle.json
