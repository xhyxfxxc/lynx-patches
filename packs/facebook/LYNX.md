# Hushfacebook (Lynx build)

## Status

Prepared on 2026-12-09 by the scheduled check as 0.27.0-lynx.1 and NOT published. The published version stays
0.25.0-lynx.1 (released 2026-11-28). 0.26.0-lynx.1 (prepared 2026-12-03) was never published; 0.27.0-lynx.1
replaces it. It waits for two things:
1. The Facebook 589.0.0.103.55 arm64-v8a app file (build 707827137, from APKMirror). The night run could not reach
   Chrome to fetch it, so `--validate` and the emulator start-up test have not been run (see "What was tested").
2. The owner's decision, open since 0.26.0, on the default-on patch "Pick the app icon" (unchanged in 0.27.0: still
   on by default, the same 6 launcher aliases; see "New in 0.26.0"). Either publish it as upstream ships it, or have
   Lynx turn that patch off by default (one changed default, a new Lynx change with its own test).

## What this is

Patches for the Facebook app (package `com.facebook.katana`), made for use with Morphe. They fit one Facebook build
only: 589.0.0.103.55, arm64-v8a build 707827137 (the arm64 bundle on APKMirror). Upstream also declares the 32-bit
build 707827136; Lynx does not test it. Facebook 588 (the build of 0.25.0 and 0.26.0) is no longer supported, and
neither are other builds or older versions. Upstream is Hushfacebook 0.27.0 by SysAdminDoc
(https://github.com/SysAdminDoc/HushFacebook), commit 382ed32. The Lynx version is 0.27.0-lynx.1 (prepared, not
published). It needs Morphe Manager 2.10.2 or newer (Morphe Desktop 2.6.3 or newer on a PC) because the patcher
moved from 2.6.0 to 2.8.2.
Terms: a "patch" rewrites the Facebook app on a PC before it is installed; the "extension" is Java code the patches
add that then runs inside the app; the "bundle" (a `.mpp` file) is the finished pack that Morphe applies.

## Why it is here

A reviewed copy of the upstream source. Lynx CI builds the bundle from this folder and publishes it as its own
Morphe source, so it is built from exactly this code, not from upstream's own file.

## What Lynx changed

1. "Report a problem" and "Source code and issues" point at Lynx, not at the upstream author's repository. Report a
   problem opens a new issue at https://github.com/xhyxfxxc/lynx-patches/issues/new (versions, phone model and the
   switches that are on are filled in as text), and the settings "source" link opens
   https://github.com/xhyxfxxc/lynx-patches/tree/main/packs/facebook. Ko-fi and the release check (off by default,
   reads the upstream author's releases) are unchanged. Files: `HushfacebookPreferenceFragment.java`,
   `ReportProblemForm.java` and the five tests that pinned the old addresses (two conflicted in the 0.27.0 merge).
2. Marked as a modified version, as the GPL asks: the bundle's name, source, website and author in
   `patches/build.gradle.kts` (this is what Morphe Manager shows), and a Lynx section at the top of `NOTICE`
   (it names upstream 0.27.0; the upstream text below it is unchanged and shown in the app under Licenses).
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
   on the Meta app that holds them, approved on Facebook). Checked on the owner's Galaxy S26 Ultra with Facebook
   588. The check against the 589 manifest (`packs/PROCESS.md`, "Link handling of the Meta packs") needs the 589
   file and has not been done.
8. Tests (2026-11-28, owner rule: remove redundant tests, add needed ones; tests are not in the bundle):
   `ShareToChatsDeclarationTest.kt` (new) pins that the share screen ships exported but switched off, with only the
   photo, video and text share filters; `ReportProblemFormTest.java` keeps only its two address pins, because the
   rest repeated `SettingsNavigationTest`. In the 0.27.0 merge two test files conflicted and were resolved by hand:
   `SettingsL10nTest` keeps the Lynx URL and takes upstream's new colour hints; `SettingsNavigationTest` keeps the
   Lynx javadoc and drops the unused `offOnScreen` helper, which only upstream's deleted Quick setups tests called.

## New in 0.27.0: what the review found

Reviewed on 2026-12-09 (no critical or high finding; see "What was reviewed"). No patch was added or removed and no
default changed. What a user gets:
1. Still 132 patches, 127 on by default. About 32 new switches, nearly all off. Two new ones are ON and only change
   the layout of the settings screen (an "own page" category and descriptions moved behind an info button).
2. "Quick setups" was removed.
3. "Restart after a setting change" now stops Facebook's own crash reporter first, then ends the process.
4. Picking a Hushfacebook icon in "Pick the app icon" now switches Facebook's own alternate icons off.
5. Chats stay in Facebook when a Messenger signed with the same key is installed ("Open chats in Messenger" is off by
   default; when on, it can start Meta's Messenger with the chat link and drops Facebook's own sign-in handoff).
6. "Copy feed photos" (new) is off by default. When on, holding a feed photo copies it; only https addresses on
   Meta's own image servers (fbcdn.net) are fetched.
7. No new network destination, permission or manifest edit was found in the source (not checked on a patched app,
   which needs the 589 file). The new "Icon picture" reader parses only a file you choose.

Open: (a) upstream issue 612 (restart shows "isn't responding") is still reported on 0.27.0; it is fixed in upstream
main after the tag (08dce2f5), not in this release. (b) The reviewer suspects that some new 589 anchors hard-fail
inside default-on patches (motion sensors in HoldAnalyticsUploads, MetaUpsellAnchors Forum, FullHeightComments,
StoryViewerCleanup, CommentSheetOptions, KeepProgressBar); only `--validate` on the 589 file proves it either way.
Reviewer notes, all LOW: the FamilySignatureTrust debug log prints 12-hex digest prefixes of signers (trust set
unchanged); two off-by-default switches (motion sensor rerouting, light tab bar in dark mode) have small edge
cases; the AMOLED theme (off) has a colour problem on 32-bit Manager (issue 685).

## New in 0.26.0 (still true)

Four patches, all on by default, made it 132 patches, 127 on (0.25.0: 128 and 123):
- "Pick the app icon" adds 6 launcher aliases (`com.facebook.katana.LoginActivity.hushfacebook_*`), each a copy of
  Facebook's own launcher entry (MAIN/LAUNCHER filter, exported, switched off), so none shows up and nothing changes
  until you pick a Hushfacebook icon. It also routes Facebook's own launcher-switching calls through the pack. It is
  not the paid-icon unlock upstream removed in 0.25.0. If you pick an icon and later patch again WITHOUT this patch,
  pick "As patched" first or the launcher icon may disappear (suspicion, not tested). This is the open question.
- "Save files to Downloads" (the only new switch that is ON): a file opened from a post is saved in the public
  Download folder, using Facebook's own download request. "Search inside profiles" and "Friends no longer on your
  list" are off (the second keeps a local list of friends' names and ids in Facebook's private storage).
- A settings export and import screen, `SettingsFileActivity` (not exported, system file picker).
- Reviewer notes, all LOW: with Debug logging on, the Friends list toast (friend names) goes to the log buffer;
  "Open chats in Messenger" (off) hands chat links to any app named like Messenger when Meta's app is absent.
- Still true from 0.25.0: "Share to Facebook chats" (on) adds an exported share screen that is declared disabled
  and does nothing until the switch of the same name (off by default) is on; then any app can hand it photos, videos
  or text (no item limit, no check that the sender granted read access). "Chat background" (on) saves the last opened
  chat's name in Facebook's private settings. The crash file is on (Download/Hushfacebook, 5 files, personal details
  removed); the switches that act for you ("Next reel in background", "Translate every comment", "Save all videos")
  are off.

## What was reviewed and what was not

The 0.26.0 to 0.27.0 update was reviewed before it was committed (`upstream-src/_audit/hushfacebook-v0.27.0-review.md`,
local, not in git): 751 files (+52,988 / -8,229), three read-only reviewers and the main session. Build files changed
only in versions and checksums (patcher 2.6.0 to 2.8.2, Manager floor 2.8.0 to 2.10.2, smali and ARSCLib commits). A
search of the 17,511 added extension lines for network, socket, WebView, class loading, crypto and cookie code found
nothing new. Not checked: the 589 anchors and the patched manifest (both need the 589 file). Earlier reviews:
`hushfacebook-v0.26.0-review.md` and the first audit, `hushfacebook-report.md`, in the same folder.

## What was tested (0.27.0-lynx.1, 2026-12-09)

Build and unit tests were still running when this text was written; their results follow in the next commit.
NOT validated on the app and NOT start-up tested: the Facebook 589.0.0.103.55 file is not on this PC.

## Upstream documentation that does not apply to this build

The upstream README, docs and CONTRIBUTING still point at upstream's own source and releases. For this build: add
the Lynx source (below), report at https://github.com/xhyxfxxc/lynx-patches/issues, and there is no Hush Unpacker.
Ignore README.md lines 4, 12-13, 25, 27, 35 (badge, Ko-fi, upstream release and add-source links), 118 (upstream
Discussions and forms), 149 (the release check reads upstream releases), 164 and 175-179 (Hush Unpacker, upstream
checksums), docs/help.md lines 3, 13, 55, 135, and CONTRIBUTING.md (upstream tracker and release steps). Line
numbers checked again on 2026-12-09: unchanged.

## Known problems that are not fixed

- Unit tests that fail on the Windows PC Lynx builds on (checked 2026-12-03, `:extensions:facebook:testDebugUnitTest`,
  JDK 25). 41 fail on JDK 21 and JDK 25 alike: FontFilePreferenceTest 12, OwnFontFileTest 8, PushStateStoreTest 6,
  JavaCrashReportTest 6, OwnEmojiTest 3, SaveFailureCauseTest 2, MediaSaveTest 1, HeaderTextTest 1, DashJoinTest 1,
  ClearLogBufferPreferenceTest 1; FontFilePreferenceTest.aFullWorkerQueueLeavesTheRowsUsable also fails on JDK 25 and
  is unstable; the four Mp4JoinTest tests fail on JDK 21 and pass on JDK 25. All are file operations (Windows refuses
  to rename a file that is still open or mapped, a second `android.util.AtomicFile` write does not land, work files
  cannot be deleted), not bugs on Android. Moving Java's temp folder changed nothing. A failure not on this list is new.
- `ReelBatchTest.aFullQueueTakesOnlyWhatFitsAndTheRestJoinLater` (`ReelBatchTest.java`, timing test with worker
  threads) failed once in the full 0.26.0 JDK 25 run and passed alone, so it is treated as unstable. If it fails
  again in a full run, look at it first.
- Open upstream issues on 0.27.0, none a confirmed P0, none reproduced by Lynx (no signed-in test): 612 (restart
  shows "isn't responding"; fixed in upstream main after the tag), 685 (AMOLED colour check on 32-bit Manager), 686,
  688, 698, 702 and 703 (cosmetic or feature gaps), 664 (a login error that is not specific to a version and was not
  reproduced). Reported against 0.26.0 and not re-checked: 648 (Double tap to skip does not skip forward on the
  Reels tab and profile Reels; fixed in upstream main), 614 (Open chats in Messenger with HushMessenger).
- Reported against 0.24.0 and earlier, not re-checked: issues 551 and 552 (Reels layout too low on a Galaxy S26
  Ultra; video stories can freeze), 528 (a crash at launch with Android 17; the pack pauses itself after three
  crashes in a minute), 505 (double seek bar).
- Sign-in can loop on accounts that have a passkey (upstream issue 273, closed with a workaround): remove the
  passkey in Accounts Center, sign in, then add it again.
- The re-signed Facebook accepts its own signing key in place of Meta's for the Meta apps on the phone, so it is
  only as private as the key Morphe Manager signs with. Keep that key private.

## How to build

In Git Bash, from this folder (needs JDK 21, the Android SDK and a GitHub token that can read packages):

    export JAVA_HOME="C:/Users/thoma/.jdks/temurin-21.0.13" ANDROID_HOME="C:/Users/thoma/Android/Sdk"
    export GITHUB_ACTOR=xhyxfxxc GITHUB_TOKEN="$(gh auth token)"
    ./gradlew :patches:generatePatchesList :patches:buildAndroid -Pversion=0.27.0-lynx.1 --no-daemon

The finished bundle is `patches/build/release/patches-0.27.0-lynx.1.mpp` (the copy in `patches/build/libs` is
an intermediate file). It is unsigned. Built inside the Lynx repository the bundle says its source state is
"unknown", because the identity check only trusts a repository whose root is this folder. The build also changes
the version line of the tracked `patches-list.json`; restore it with `git checkout -- patches-list.json`.

## How to add it to Morphe Manager

On the phone: Sources, plus, paste

    https://raw.githubusercontent.com/xhyxfxxc/lynx-patches/main/packs/facebook/patches-bundle.json
