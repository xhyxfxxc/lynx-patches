# Hushfacebook (Lynx build)

## Status

0.29.0-lynx.1 was prepared on 2026-12-25 by the scheduled check and tested on this PC. It is published only after the
Lynx CI build has passed (LYNX.md is the release notes). The last published version is 0.28.0-lynx.1 (2026-12-15).
Publishing upgrades that pass the gates follows the owner's decision of 2026-12-11.

Needs Morphe Manager 2.12.0 or newer (patcher 2.9.1; Morphe Desktop 2.8.0 or newer on a PC), so update Manager on the
phone first. It patches Facebook 591.1.0.61.56 (arm64-v8a build 708120120, tested) and still 589.0.0.103.55 (arm64-v8a
build 707827137). Upstream also declares the 32-bit builds 708120119 and 707827136, which Lynx has not tested.
Facebook 588 and older are not supported.

## What this is

Patches for the Facebook app (`com.facebook.katana`) for use with Morphe. They fit these builds only: Facebook
591.1.0.61.56 (708120120, and 708120119 for 32-bit phones) and 589.0.0.103.55 (707827137, and 707827136 for 32-bit
phones). Upstream is Hushfacebook 0.29.0 by SysAdminDoc (https://github.com/SysAdminDoc/HushFacebook), commit 86bb097;
the Lynx version is 0.29.0-lynx.1. It needs Morphe Manager 2.12.0 or newer (Morphe Desktop 2.8.0 or newer on a PC): the
patcher moved from 2.9.0 to 2.9.1. Upstream also adds three patches for Facebook Lite (see below). Terms: a "patch"
rewrites the app on a PC before it is installed; the "extension" is Java code the patches add, which then runs inside
the app; the "bundle" (`.mpp`) is the finished pack that Morphe applies.

## Why it is here

A reviewed copy of the upstream source. Lynx CI builds the bundle from this folder and publishes it as its own Morphe
source, so it is built from exactly this code, not from upstream's own file.

## What Lynx changed

1. "Report a problem" and "Source code and issues" point at Lynx, not at the upstream author's repository. Report a
   problem opens a new issue at https://github.com/xhyxfxxc/lynx-patches/issues/new (versions, phone model and the
   switches that are on go in as text); the settings "source" link opens
   https://github.com/xhyxfxxc/lynx-patches/tree/main/packs/facebook. Ko-fi and the release check (off by default,
   reads the upstream author's releases) are unchanged. Files: `HushfacebookPreferenceFragment.java`,
   `ReportProblemForm.java` and the five tests that pinned the old addresses (checked after the 0.29.0 merge: the Lynx
   addresses are still in place).
2. Marked as a modified version, as the GPL asks: the bundle's name, source, website and author in
   `patches/build.gradle.kts` (shown by Morphe Manager) and a Lynx section at the top of `NOTICE` (it names upstream
   0.29.0; upstream's text below it is unchanged and shown in the app under Licenses).
3. Build fix: `gradle/verification-metadata.xml` had no checksum for small metadata files the build downloads
   (junit-bom 5.14.4, Bouncy Castle BOM 1.85, Guava 33.8.0 parent; and, new with 0.28.0, `groovy-bom-4.0.29.pom` and
   `junit-bom-5.13.3.pom`, which sit in the same components as the `.module` files upstream lists). None is in the
   bundle. Each was added only after matching the file with the SHA-256 Maven Central shows (the two new ones on
   2026-12-15 against the published `.sha256` files; the files Gradle downloaded hash to the same values:
   groovy-bom c24277de...bca9, junit-bom e3b93e9b...d68e). Verification stays on.
4. Build fix: `helper/build.gradle.kts` read every dot-separated part of the version as a number, so a suffix such
   as 0.28.0-lynx.1 stopped the build. It now reads only the part before the dash.
5. Hush Unpacker (`helper/`) is not published by Lynx: its source stays, its APK is not built (that needs
   `helper/keystore.properties`, which does not exist here). Upstream uses it for the Android 9 and 10 build of
   Facebook, and now also for Facebook Lite: Lite has to be run through it before patching (see "New in 0.29.0"). So a
   Lite user needs upstream's own Hush Unpacker APK or script.
6. Build fix: the dependency checksum list also accepts the Linux build of the Android resource tool aapt2 (Google's
   own published checksum), because upstream builds only on Windows and Lynx builds on Linux. Since 0.28.0 the build
   uses aapt2 9.5.3-16666295 (Android Gradle plugin 9.5.3): `aapt2-9.5.3-16666295-linux.jar` is
   fa1014cb1431622d292ef55ba870e75882ea19987bec541698b912f446a2d08f, read on 2026-12-15 from
   https://dl.google.com/android/maven2/com/android/tools/build/aapt2/9.5.3-16666295/aapt2-9.5.3-16666295-linux.jar.sha256
   (the same file shows upstream's windows value, so the method is the same). The 9.1.0 entry stays.
7. Help (2026-11-26, owner request; docs only, not in the bundle): `docs/help.md`, entry "Facebook links from other
   apps don't open in Facebook", has a part on moving only Facebook's addresses with adb (`pm set-app-links`: denied
   on the Meta app that holds them, approved on Facebook; the part sits under "Moving only Facebook's addresses with a
   PC (adb)"). Checked on a Galaxy S26 Ultra with Facebook 588. Checked after the 0.28.0 merge (2026-12-15): the part
   is still there, the four steps unchanged (upstream reworded the entry above it and added an entry "Instagram links
   open the wrong Instagram"). The check against the 589 manifest (`packs/PROCESS.md`, "Link handling of the Meta
   packs") is not done: an unattended run leaves that comparison to the owner's session. Checked after the 0.29.0 merge
   (2026-12-25): the part is still there. The 591 manifest comparison is not done either, for the same reason.
8. Tests (2026-11-28, owner rule: remove redundant tests, add needed ones; not in the bundle):
   `ShareToChatsDeclarationTest.kt` (new) pins that the share screen ships exported but switched off, with only the
   photo, video and text share filters; `ReportProblemFormTest.java` keeps only its two address pins. `SettingsL10nTest`
   keeps the Lynx URL and takes upstream's colour hints; `SettingsNavigationTest` keeps the Lynx javadoc and drops the
   unused `offOnScreen` helper (both from the 0.27.0 merge). The 0.28.0 changes are checksums, NOTICE and version
   only, so no test was added or removed this time; both Lynx tests pass. The only Lynx changes for
   0.29.0 are the NOTICE version and these docs, so no test was added or removed.
9. Unsigned bundle: upstream signs its bundle with its own key and ships the public half as `morphe-signing.pub`
   (key 18e3a677ca5d26a1) plus a signing task that falls back to `~/.ssh/hushfacebook_morphe_signing.key`. The Lynx
   bundle is unsigned: Lynx has no such key, the build prints a warning saying so, and the Lynx `patches-bundle.json`
   (written by the Pack workflow) carries no key, so Manager takes the unsigned bundle from the Lynx source.
   `morphe-signing.pub` stays as upstream ships it; it is upstream's public key, the Lynx build and index do not use
   it, and "Signed by 18e3 a677 ca5d 26a1" in upstream's README does not apply to this build. The Morphe build plugin
   is now `software.morphe.patches` 2.3.1, from the Gradle Plugin Portal. Its checksums in
   `verification-metadata.xml` are upstream's; checked on 2026-12-25 against the portal's published sha1 for the jar,
   the `.module` and the two poms, and the jar's SHA-256 (5a581860...6f6a) equals the metadata. The Morphe patcher
   2.9.1 jar and `.module` hashes in the metadata (63e2584b...5130, 22a97e4e...d42c) equal the `.sha256` files that
   MorpheApp's GitHub Packages publishes (Maven Central does not carry 2.9.1).

## New in 0.29.0 (plain words)

- 139 Facebook patches, 134 on by default (0.28.0: 133 and 128). None was removed or renamed and no default changed.
- Six new patches that are applied by default, each with its in-app switch off:
  - "Appear offline": Facebook stops telling your friends you're active, and you still see who is. Meta can see it's on.
  - "Default group order": your groups open sorted as you choose (Most relevant, Recent activity, New posts).
  - "Delete your posts" (the "Delete your posts in bulk" switch): pick your own posts and shares from a list, or by date,
    and delete them one every 3 seconds, up to a daily limit you set. Deleting cannot be undone.
  - "Skip sensitive content covers": shows photos and videos without the "Sensitive content" cover.
  - "Sort group search results": groups with the most members first.
  - "Upload photos in HD": photos you post keep up to 6144 pixels on the long side instead of 2048.
- New settings, all off:
  - "Open missing replies on the web" opens Facebook's own website inside the app, signed out, in a separate web
    profile, when View replies shows nothing. It works for public posts.
  - "Open photos at full size" loads the largest copy Facebook has. It uses more data and Meta can see it's on.
  - "Classic Home and Menu tabs" puts the older tab bar back on accounts Facebook moved to Reels first.
  - Menu layout rows (show every tile, how many tiles before See more, tile order), "Search tab" in the tab bar, and
    a small Off and On picture behind the "?" next to most look settings.
- Facebook Lite 543.0.0.6.108 (arm64-v8a build 517902000, 32-bit 517902008) is new, with three patches that are ON as
  soon as Lite is patched and have no in-app switch: Hide sponsored posts in Lite, Video controls in Lite, Download
  videos in Lite. Lite must
  first be run through Hush Unpacker, which Lynx does not publish (item 5). Lynx did not test Lite at all.
- Many fixes for Reels, picture-in-picture, comments, the Menu (upstream issue 727) and the speed button (see upstream
  `CHANGELOG.md`). Lynx did not test any of them.

## What the review found

Reviewed 2026-12-25 (`upstream-src\_audit\hushfacebook-v0.29.0-review.md`, local, not in git; four read-only reviewers
and the main session; 1,285 files, +104,488 / -16,222). No critical or high security finding.
1. New extension code: the reviewer found nothing that sends data out or reads cookies, tokens or the clipboard, and no
   JavaScript bridge. The new signed-out
   web page (off) loads `https://m.facebook.com` comment pages in its own web profile, and loads nothing if that
   profile cannot be set. Lite's video download accepts only https MP4 links on Meta's image servers, after a menu tap.
2. Changed extension code: safe. 53 new settings, only one of them on (a child of two switches that are off). No
   existing default flipped, and both Lynx addresses are intact.
3. Patches: safe, with the advice to run `--validate` first. One manifest change: `supportsPictureInPicture` on the
   story viewer screen (no new exported component). No network or process at patch time.
4. Build files, tests, tools: no build-time download, secret read or script wired into Gradle. Version numbers, test
   settings and a new extension module for Lite. No new repository.
5. Cons to know before turning things on: "Delete your posts in bulk" has no extra "are you sure" dialog beyond the
   Delete button, and it cannot be undone. With "Download any reel" on (it is on by default), every Reels video draws
   on a TextureView, which may cost more battery (not measured). Tablets (screen 600 dp or wider) get reel rescaling
   and bar moves with no switch. A "ready-made APK" note shows when the app was not installed by Morphe Manager (so an
   adb or Desktop install sees it).
6. Upstream issues fixed on main after the 0.29.0 tag, so not in this build: 575, 774, 776 and 772 (the sent-requests
   feature matches English labels only). Upstream 724: "Classic Home and Menu tabs" breaks the Reels overlay on 591
   (off by default).

## What was not reviewed

Most changed fingerprints (the code patterns each patch looks for) were only searched with grep, and the tests were only
searched with grep. Facebook Lite was not run.

## New in 0.28.0 (still true)

- 133 patches, 128 on by default (0.27.0: 132 and 127). The new one, "Audio delay" (shifts the sound of videos and
  reels against the picture), is default-selected but its runtime switch is off. None was removed; the supported
  build and the signers are unchanged (589.0.0.103.55, builds 707827137 and 707827136).
- About 22 new settings, all off or empty, except "AMOLED black theme" (a switch for the patch that is itself off by
  default, so it changes nothing unless you patch with it). Examples: Pause title and Allow 5 more minutes (opening
  pause), Pinch to zoom reels, Hold a video story for 2x, 3-dot menu order, Hide reels with few likes, View-only
  comments, Likes and reactions shortcut, Hide listings that only ship, Hide eBay listings, Hide the Discover button
  in Groups, App icon in recent apps, Feed behind the status bar, "Switches Meta can see" (a list). "Show hidden
  comments" (off) loads the comments Facebook hides behind its own row through Facebook's own loader, so Facebook
  sees a request you did not tap; it carries the red warning mark.
- Instagram links inside Facebook (a story's profile link too) open in the app Android uses for instagram.com, so a
  copy of Instagram under another package name gets them once Android picks it; "Instagram links open in" under Links
  and sharing lets you choose. It is part of "Restore screens on re-signed builds" (on by default). The code only
  passes the link on to whichever app Android (or you) pick; it names no fixed package and opens no browser itself.
- "Restart" in the settings now ends Facebook from a small helper process (the fixed command
  `/system/bin/kill -9` on its own process id), the upstream fix for the "isn't responding" problem (upstream issue 612,
  the one that 0.27.0 still showed). Not tested here: it needs a signed-in phone.
- Facebook now always answers Meta's own certificate for its own package ("ownSignersPatch" is applied in every
  build). That already happened before, inside "Restore screens on re-signed builds". The patched app's permission list
  is unchanged (see "What was tested").
- "Skip the Forum app offer" also hides Facebook's Forum cards. A count of how often you opened Facebook today is kept
  in the app's private settings (it starts over at midnight). Holding a setting row copies that row's name.
- Many fixes for Reels, stories, comments and Marketplace (see upstream `CHANGELOG.md`), among them upstream issues 685
  (the AMOLED colour check on 32-bit phones), 686 and 688. None of them was tested by Lynx.

## New in 0.27.0 (still true)

- "Quick setups" was removed. Picking a Hushfacebook icon switches Facebook's own alternate icons off. Chats stay in
  Facebook when a Messenger signed with the same key is installed ("Open chats in Messenger" is off; when on, it can
  start Meta's Messenger with the chat link and drops Facebook's own sign-in handoff). "Copy feed photos" (off): holding
  a feed photo copies it; only https addresses on Meta's image servers (fbcdn.net) are fetched. The "Icon picture"
  reader parses only a file you choose. Two new layout switches (an "own page" category, descriptions behind an info
  button) are ON and only change the settings screen.
- Reviewer notes (LOW): the FamilySignatureTrust debug log prints 12-hex digest prefixes of signers (trust set
  unchanged); two off-by-default switches (motion sensor rerouting, light tab bar in dark mode) have small edge cases.

## New in 0.26.0 (still true)

Four patches, all on by default (0.25.0 had 128 patches and 123 on):
- "Pick the app icon" adds 6 launcher aliases (`com.facebook.katana.LoginActivity.hushfacebook_*`), copies of
  Facebook's own launcher entry (MAIN/LAUNCHER filter, exported, switched off): none shows up and nothing changes
  until you pick a Hushfacebook icon. It also routes Facebook's launcher-switching calls through the pack. If you pick
  an icon and later patch again WITHOUT this patch, pick "As patched" first (suspicion, not tested).
- "Save files to Downloads" (the only new switch that is ON) saves a file opened from a post in the public Download
  folder. "Search inside profiles" and "Friends no longer on your list" (keeps friends' names and ids in Facebook's
  private storage) are off. The settings export and import screen `SettingsFileActivity` is not exported.
- Reviewer notes, all LOW: with Debug logging on, the Friends list toast (friend names) goes to the log buffer;
  "Open chats in Messenger" (off) hands chat links to any app named like Messenger when Meta's app is absent.
- From 0.25.0: "Share to Facebook chats" (on) adds an exported share screen declared disabled, which does nothing
  until the switch of the same name (off) is on; then any app can hand it photos, videos or text (with no limit on the
  number of items, and without checking that the sender granted read access). "Chat background" (on) saves the last opened chat's name in Facebook's
  private settings. The crash file is on (Download/Hushfacebook, 5 files, personal details removed).

## What was tested (0.29.0-lynx.1, 2026-12-25)

Run unattended on the Lynx PC (without a phone or a signed-in account, with the emulator for the start-up test); logs
and results are in
`C:\Users\thoma\Morpheapp\out\facebook\lynx-0.29.0\` (local, not in git).
- App files: `com.facebook.katana_591.1.0.61.56-708120120_5dpi_16feat_..._apkmirror.com.apkm`, 309,870,084 bytes,
  SHA-256 d9a30faabc61d6b127bfe3b907436a2a6fed5e6d9acb640a75c2ff5562889bf1 (signature checked when it was fetched). It
  is the APKMirror bundle with 5 screen densities and 16 feature splits, so its hash differs from the one upstream's
  README lists for 708120120 (1593f098..., the 160-640dpi bundle). And the 589 file of 0.28.0 (build 707827137). The
  32-bit builds are not on this PC.
- Build (JDK 21, `:patches:generatePatchesList :patches:buildAndroid -Pversion=0.29.0-lynx.1
  -Pandroid.builder.sdkDownload=false`): succeeded with Gradle dependency verification on, no SDK component added.
  `patches-0.29.0-lynx.1.mpp`, 12,879,724 bytes, SHA-256
  7bf7c83b852b1b78ccb742b073ea376403fbe62220c95008254276044cca21ce; the build checks it holds 142 patches and all
  three non-empty dex payloads, and warns that it is unsigned (item 9). The build ran before this file was committed, so
  it stamped the bundle with time 0; CI builds it again from the commit. The build rewrites the version line of the
  tracked `patches-list.json`; it was restored and is not committed.
- Validate (`--validate`, Morphe Desktop 2.8.0, default selection, never `-f`): on 591, success, 134 patches applied,
  0 failed, no SEVERE or exception line; on 589, the same (134 applied, 0 failed). The 5 patches that are off by default
  were skipped (Clone install, AMOLED black theme, Material You theme, GmsCore support, Disable Play Store updates).
  Against 0.28.0 (128 applied): the same 128 plus the six new ones, none gone. One notice, not an error: "Hide suggested
  and promoted posts" found 9 of 15 suggested feed unit classes (6 left Facebook before 591, expected) and went on.
  With "AMOLED black theme" enabled as well (591): success, 135 applied, 0 failed. The three Lite patches were not run
  (no Lite app file).
- Patched APK: 348,422,813 bytes on 591 (161,180,770 on 589). The 591 one is bigger than 0.28.0's because the 591
  bundle includes native libraries and more splits.
- Patched manifest (`aapt2 dump xmltree`, `manifest_dump.py` beside the logs): against the original 591 file, the
  permission and exported-component differences are the same as 0.28.0 had against the original 589 file (the
  `app.hushfacebook.*` permissions replacing `com.facebook.*` ones, the exported but switched-off share screen, the six
  switched-off launcher aliases, `OpenInFacebook`, `SettingsFileActivity`). The only differences in the full component
  lists are non-exported Facebook screens and one receiver that Facebook itself added or removed between 589 and 591,
  which get the same permission rename. The one other change is `supportsPictureInPicture` on
  `StoryViewerActivity`. No new permission or exported component comes from the pack. Between original 589 and 591,
  Facebook itself added two exported components and removed four.
- Hosts (`tools/bundle_hosts.py`, against 0.28.0-lynx.1): none added; one removed (`qpz.fr`, a false hit in 0.28.0).
  `m.facebook.com` was already in the bundle as a bare name and is now a full address (the signed-out comment page, off
  by default, `MissingReplies.java`); Meta's image servers (`fbcdn.net`, `fbsbx.com`, `cdninstagram.com`, checked before
  a download) were already there.
- Emulator start-up test (`tools/emu_smoke.py`, emulator-5584, no phone): VERDICT PASS (exit 0). Original and patched
  591 both stay on `FbExperimentalLoggedOutBloksActivity` under Android's notification prompt with 0 fatal, 0 ANR and
  0 class errors; the patched app logged 7 lines with the patch tags, the original none.
- Patch tests (JDK 21, `:patches:test`): 2,071 run (1,184 in `test`, 887 in `fixtureTest`), 0 failed, 676 skipped
  (fixture tests, which skip when no Facebook file folder is set).
- Fixture tests (`:patches:fixtureTest`, JDK 21, `HUSHFACEBOOK_FIXTURE_DIR` holding the 591 and 589 arm64 files): 887
  run, 812 passed, 74 failed, 1 skipped (the Android 9 refusal test). All 74 are files that are not on this PC and none is
  a fingerprint or patch failure on an arm64 file: 69 "an ABI went unchecked" (no 32-bit build), 1
  `PushDiagnosticsFixtureTest` ("armeabi-v7a fixture missing"), 1 `AppCompatibilitiesMatchFixturesTest` ("one retained
  fixture", expected 4, was 2) and 3 Facebook Lite tests that need a `lite` fixture folder
  (`AppCompatibilitiesMatchFixturesTest`, `HideSponsoredPostsInLiteFixtureTest`, `LiteVideoFixtureTest`).
- Extension tests (`:extensions:facebook:testDebugUnitTest`, JDK 25, temurin-25.0.5.1): 7,979 run, 7,937 passed, 42
  failed, 0 skipped. The 42 are the known Windows failures under "Known problems", the same names as the 0.28.0 run;
  none is new.
- Facebook Lite extension tests (`:extensions:facebooklite:testDebugUnitTest`, JDK 21): 14 run, 14 passed.
- Test review: the only Lynx changes are the NOTICE version and docs, so no test was added or removed.

Not tested: signed-in screens, any new switch, Facebook Lite, the 32-bit builds, a phone, an upgrade over an installed
0.28.0 build, the link-handling comparison of the 591 manifest.

## Upstream documentation that does not apply to this build

The upstream README, docs and CONTRIBUTING still point at upstream's own source and releases. For this build: add the
Lynx source (below), report at https://github.com/xhyxfxxc/lynx-patches/issues, there is no Hush Unpacker, and the
bundle is unsigned. Ignore README.md lines 4, 12-13, 25, 27, 37 (badge, Ko-fi, upstream release and add-source
links), 128 (Discussions), the release check near line 66 (it reads upstream releases), the download and checksum
sections near line 180 (upstream release checksums and signing, Hush Unpacker), docs/help.md lines 3, 13, 55, 139, and
CONTRIBUTING.md (upstream tracker and release steps). Line numbers checked 2026-12-25.

## Known problems that are not fixed

- Unit tests that fail on the Windows PC Lynx builds on (checked 2026-12-25, `:extensions:facebook:testDebugUnitTest`,
  JDK 25, 7,979 tests in 0.29.0): FontFilePreferenceTest 13 (one is unstable), OwnFontFileTest 8, PushStateStoreTest 6,
  JavaCrashReportTest 6, OwnEmojiTest 3, SaveFailureCauseTest 2, MediaSaveTest 1, HeaderTextTest 1, DashJoinTest 1,
  ClearLogBufferPreferenceTest 1 (41 fail on JDK 21 too; the four Mp4JoinTest tests fail on JDK 21 only). All are file
  operations: Windows refuses to rename a file that is still open or mapped, a second `android.util.AtomicFile`
  write does not land, work files cannot be deleted. Not bugs on Android. A failure not on this list is new.
- `ReelBatchTest.aFullQueueTakesOnlyWhatFitsAndTheRestJoinLater` (timing test) failed once in the 0.26.0 full run,
  passed alone and in the 0.27.0, 0.28.0 and 0.29.0 runs: unstable. If it fails again in a full run, look at it first.
- Opt-in upstream bugs against 0.29.0: 724 ("Classic Home and Menu tabs" breaks the Reels overlay on 591), and 575,
  774, 776 and 772, fixed on upstream main after the tag. None is P0 or a default-on P1.
- Still open from earlier and not re-checked: 698, 702, 703 (cosmetic or feature gaps), 664 (a login error, not version
  specific, not reproduced), 648 (Double tap to skip does not skip forward on Reels), 614, 551, 552, 528 (a crash at
  launch with Android 17; the pack pauses itself after three crashes in a minute), 505. 727 (no row in the newer Menu)
  is fixed in 0.29.0 by upstream's changelog, not tested by Lynx.
- Sign-in can loop on accounts that have a passkey (upstream issue 273): remove the passkey in Accounts Center, sign
  in, then add it again.
- The re-signed Facebook accepts its own signing key in place of Meta's for the Meta apps on the phone, so it is
  only as private as the key Morphe Manager signs with. Keep that key private.

## How to build

In Git Bash, from this folder (needs JDK 21, the Android SDK and a GitHub token that can read packages):

    export JAVA_HOME="C:/Users/thoma/.jdks/temurin-21.0.13" ANDROID_HOME="C:/Users/thoma/Android/Sdk"
    export GITHUB_ACTOR=xhyxfxxc GITHUB_TOKEN="$(gh auth token)"
    ./gradlew :patches:generatePatchesList :patches:buildAndroid -Pversion=0.29.0-lynx.1 --no-daemon

The bundle is `patches/build/release/patches-0.29.0-lynx.1.mpp` (unsigned; the copy in `patches/build/libs` is an
intermediate file). Built inside the Lynx repository it says its source state is "unknown". The build also changes the
version line of the tracked `patches-list.json`; restore it with `git checkout -- patches-list.json`.

## How to add it to Morphe Manager

On the phone: Sources, plus, paste

    https://raw.githubusercontent.com/xhyxfxxc/lynx-patches/main/packs/facebook/patches-bundle.json
