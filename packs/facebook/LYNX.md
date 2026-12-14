# Hushfacebook (Lynx build)

## Status

0.28.0-lynx.1 was released on 2026-12-15 by the scheduled check (owner decision of 2026-12-11 to publish upgrades that
pass the gates; LYNX.md is the release notes). It replaces the published 0.27.0-lynx.1 (released 2026-12-11, on the
owner's decision of that day: "automatically adapt to the latest versions going forward and publish them whenever you
can; but note if there are any cons."). The default-on patch "Pick the app icon" ships as upstream ships it: its six
launcher aliases stay switched off until you pick an icon.

Needs Morphe Manager 2.11.0 or newer (patcher 2.9.0; Morphe Desktop 2.7.0 or newer on a PC), so update Manager on the
phone first. Facebook 589.0.0.103.55 (arm64-v8a build 707827137; upstream also declares the 32-bit build 707827136, not
tested by Lynx). Facebook 588 and older are no longer supported.

The Facebook 589.0.0.103.55 arm64-v8a app file (build 707827137, APKMirror) is the one fetched on 2026-12-11. The
bundle passed `--validate` on it (128 of 128 default patches applied) and the emulator start-up test (see "What was
tested"). The link-handling comparison of the 589 manifest is still left for the owner's session (see "What Lynx
changed", item 7).

## What this is

Patches for the Facebook app (`com.facebook.katana`) for use with Morphe. They fit one build only: Facebook
589.0.0.103.55, arm64-v8a build 707827137. Upstream also declares the 32-bit build 707827136 (not tested by Lynx).
Facebook 588 and older are no longer supported, nor are other builds or older versions.
Upstream is Hushfacebook 0.28.0 by SysAdminDoc (https://github.com/SysAdminDoc/HushFacebook), commit 1a38ccb; the Lynx
version is 0.28.0-lynx.1. It needs Morphe Manager 2.11.0 or newer (Morphe Desktop 2.7.0 or newer on a PC): the patcher
moved from 2.8.2 to 2.9.0. Terms: a "patch" rewrites the app on a PC before it is installed; the "extension" is Java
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
   `ReportProblemForm.java` and the five tests that pinned the old addresses (checked after the 0.28.0 merge: all five
   still carry the Lynx addresses).
2. Marked as a modified version, as the GPL asks: the bundle's name, source, website and author in
   `patches/build.gradle.kts` (shown by Morphe Manager) and a Lynx section at the top of `NOTICE` (it names upstream
   0.28.0; upstream's text below it is unchanged and shown in the app under Licenses).
3. Build fix: `gradle/verification-metadata.xml` had no checksum for small metadata files the build downloads
   (junit-bom 5.14.4, Bouncy Castle BOM 1.85, Guava 33.8.0 parent; and, new with 0.28.0, `groovy-bom-4.0.29.pom` and
   `junit-bom-5.13.3.pom`, which sit in the same components as the `.module` files upstream lists). None is in the
   bundle. Each was added only after matching the file with the SHA-256 Maven Central shows (the two new ones on
   2026-12-15 against the published `.sha256` files; the files Gradle downloaded hash to the same values:
   groovy-bom c24277de...bca9, junit-bom e3b93e9b...d68e). Verification stays on.
4. Build fix: `helper/build.gradle.kts` read every dot-separated part of the version as a number, so a suffix such
   as 0.28.0-lynx.1 stopped the build. It now reads only the part before the dash.
5. Hush Unpacker (`helper/`, only for the Android 9 and 10 build of Facebook) is not published by Lynx: its source
   stays, its APK is not built (that needs `helper/keystore.properties`, which does not exist here).
6. Build fix: the dependency checksum list also accepts the Linux build of the Android resource tool aapt2 (Google's
   own published checksum), because upstream builds only on Windows and Lynx builds on Linux. With 0.28.0 the build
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
   packs") is not done: an unattended run leaves that comparison to the owner's session.
8. Tests (2026-11-28, owner rule: remove redundant tests, add needed ones; not in the bundle):
   `ShareToChatsDeclarationTest.kt` (new) pins that the share screen ships exported but switched off, with only the
   photo, video and text share filters; `ReportProblemFormTest.java` keeps only its two address pins. `SettingsL10nTest`
   keeps the Lynx URL and takes upstream's colour hints; `SettingsNavigationTest` keeps the Lynx javadoc and drops the
   unused `offOnScreen` helper (both from the 0.27.0 merge). The 0.28.0 changes are checksums, NOTICE and version
   only, so no test was added or removed this time; both Lynx tests pass.
9. Unsigned bundle (new, 0.28.0): upstream now signs its bundle with its own key, and ships the public half as
   `morphe-signing.pub` (key 18e3a677ca5d26a1) plus a signing task that falls back to `~/.ssh/hushfacebook_morphe_signing.key`.
   The Lynx bundle is unsigned: Lynx has no such key, the build prints a warning saying so, and the Lynx
   `patches-bundle.json` (written by the Pack workflow) carries no key, so Manager takes the unsigned bundle from the
   Lynx source. `morphe-signing.pub` stays as upstream ships it; it is upstream's public key, it is not used by the
   Lynx build or index, and "Signed by 18e3 a677 ca5d 26a1" in upstream's README does not apply to this build. The
   Morphe build plugin is now `software.morphe.patches` 2.3.0 (artifact `software.morphe:morphe-patches-gradle-plugin`),
   the renamed `app.morphe.patches` 2.1.0, from the Gradle Plugin Portal, which was already a plugin repository. Its
   checksums in `verification-metadata.xml` are upstream's ("Generated by Gradle"); checked on 2026-12-15 against the
   portal, which publishes only sha1 and md5 for the jar: sha1 fd5753bb3ec6d32bb8ed51c0df3dc9c022a110f9 equals the
   cached jar's, and that jar's SHA-256 (ab80d193...85b6b2b) equals the value in the metadata; the `.module` and the
   marker pom match the portal's sha1 too.

## New in 0.28.0 (plain words)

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

## What the review found

Reviewed 2026-12-15 (`upstream-src\_audit\hushfacebook-v0.28.0-review.md`, local, not in git; three read-only
reviewers and the main session; 299 files, +25,549 / -3,518). No critical or high security finding.
1. The extension (reviewer A): safe. No new network destination, no storage outside the app, no cookie or token
   reading. The main session also searched the 19,127 added extension lines (tables excluded) for network, socket,
   WebView, class loading, cookie, Base64 and cipher code: only the Instagram link probes (`InstagramApp.java`), a
   link probe intent in `SupportedLinks.java`, an animator-scale setting read, and the restart helper process
   (`Utils.java`: fixed `/system/bin/kill -9` of its own pid, used by the Restart row only).
2. The patches (reviewer B): safe, with the advice to run `--validate` first. No manifest edit, permission, component or
   process was added, and nothing runs at patch time that touches the network. Reviewer B suspected that four new
   anchors would hard-fail inside default-on patches ("Pick the app icon", "Turn off auto-translation", "Hold back
   analytics uploads", "Hide Meta upsells"). Settled on 2026-12-15: `--validate` applied all 128 default patches on the
   589 file and failed none.
3. Tests, scripts, docs, build files (reviewer C and the main session): no script, download or secret at build time.
   The Gradle wrapper moved to 9.9.4 with Gradle's official checksums; the Morphe patcher to 2.9.0 (from MorpheApp's
   GitHub Packages, as before); the build plugin was renamed (item 9). No new repository, task or download. 58 new
   verification components, none a key or trust entry. The two blockers were the missing Linux aapt2 checksum (item 6)
   and the NOTICE header (item 2), both fixed here; the two poms (item 3) turned up in the first build.
4. LOW notes: Android package-manager calls when an Instagram link is launched; a layout listener in the speaker
   spot code; the opening-pause settings are read on the main thread.
5. Upstream issues since 2026-12-12: 727 (see Known problems), 734, 733 and 731 (none a P0).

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
  until the switch of the same name (off) is on; then any app can hand it photos, videos or text (no item limit, no
  check that the sender granted read access). "Chat background" (on) saves the last opened chat's name in Facebook's
  private settings. The crash file is on (Download/Hushfacebook, 5 files, personal details removed).

## What was tested (0.28.0-lynx.1, 2026-12-15)

Run unattended on the Lynx PC (no phone, no signed-in account; the emulator for the start-up test); logs and results in
`C:\Users\thoma\Morpheapp\out\facebook\lynx-0.28.0\` (local, not in git).
- App file: the one from 2026-12-11, `com.facebook.katana_589.0.0.103.55-707827137_2dpi_d4003b23b2fd12c9f0dcc448edaee396_apkmirror.com.apkm`,
  137,654,359 bytes, SHA-256 b984a6b1d545c26f43f8bba0ab33d84ccdd1cb0573277ccf4e542ae3cfc14788 (equal to the value
  upstream's README lists for 707827137), kept in C:\Users\thoma\Morpheapp\apks\com.facebook.katana\589.0.0.103.55\.
  The 32-bit build 707827136 is not on the PC.
- Build (JDK 21, `:patches:generatePatchesList :patches:buildAndroid -Pversion=0.28.0-lynx.1`): succeeded with Gradle
  dependency verification on. The first attempt failed only on the two missing poms of item 3 (log kept), then passed
  with them. `patches-0.28.0-lynx.1.mpp`, 11,561,665 bytes, SHA-256
  be7fa192579d11745bcaa60069722f0d5aeec2b23e2a194769f72c53a7e712b1; the build checks it holds 133 patches and all
  three non-empty dex payloads, and warns that it is unsigned (item 9). The build rewrites the version line of the
  tracked `patches-list.json`; it was restored and is not committed.
- Validate (`--validate`, Morphe Desktop 2.7.0, patcher 2.9.0, default selection, never `-f`): success, 128 patches
  applied, 0 failed, no SEVERE or exception line; the 5 patches that are off by default were skipped (Clone install,
  AMOLED black theme, Material You theme, GmsCore support, Disable Play Store updates). Against 0.27.0 (127 applied): the same 127 plus "Audio delay", none gone. One notice, not an error: "Hide suggested and
  promoted posts" found 9 of 15 suggested feed unit classes (6 left Facebook before 589, expected) and went on. The
  patched APK is 160,582,754 bytes. With the off-by-default "AMOLED black theme" enabled as well: success, 129 applied, 0
  failed (patched APK 161,741,922 bytes).
- Patched manifest (`aapt2 dump xmltree`, listed with `manifest_dump.py` beside the logs): the declared and used
  permission lines (7 + 98 = 105) and the exported components are identical to the 0.27.0 patched app listed with the
  same script: no difference in the permission and exported lists, none in the full component list (1,399 components).
  So no new permission, no new exported component, nothing gone. Against the original 589 file the differences are the
  ones Hushfacebook adds on purpose (the `app.hushfacebook.*` permissions replacing `com.facebook.*` ones, the exported
  but switched-off share screen, the six switched-off launcher aliases, `OpenInFacebook`, `SettingsFileActivity`) and
  nothing else exported. The link-handling check is not done (item 7).
- Hosts (`tools/bundle_hosts.py`, against the 0.27.0-lynx.1 bundle built on 2026-12-09): 4 added, 0 removed. `www.instagram.com`
  (a link address built for the Instagram handoff, `InstagramApp.java`; the code only offers the link to another app),
  `forum.facebook.com` (a text the Forum card filter looks for, `MetaUpsells.java`) and `l.messenger.com` (recognised as
  Meta's redirect wrapper in a link, `ExternalBrowser.java`; nothing connects to it) are all in the extension.
  `qpz.fr` in `classes.dex` is a false hit: the bytes "qPZ.Fr" inside compiled code, not a string.
- Emulator start-up test (`tools/emu_smoke.py`, emulator-5584, no phone): VERDICT PASS (exit 0). Original and patched
  both stay on `FbExperimentalLoggedOutBloksActivity` with 0 fatal, 0 ANR and 0 class errors; the patched app logged 7
  lines with the patch tags, the original none.
- Patch tests (JDK 21, `:patches:test`): 1,939 run (1,121 in `test`, 818 in `fixtureTest`), 0 failed, 627 skipped
  (the fixture tests, which skip when no Facebook file folder is set; 0.27.0: 1,906 run, 611 skipped).
- Fixture tests (`:patches:fixtureTest`, JDK 21, `HUSHFACEBOOK_FIXTURE_DIR` set to the folder that holds the 589 file as
  `facebook-589.0.0.103.55-arm64-v8a.apkm`): 818 run, 750 passed, 68 failed, 1 skipped (the Android 9 refusal test: no
  Android 9 build in the folder). All 68 failures are the missing 32-bit build 707827136 and none is a fingerprint or
  patch failure on the arm64 file: 55 "an ABI went unchecked" (expected arm64-v8a and armeabi-v7a, was arm64-v8a only), 11
  `MaterialYouTokenFixtureTest` "one fixture for each declared build" (expected 2, was 1), 1 `PushDiagnosticsFixtureTest`
  ("armeabi-v7a fixture missing") and 1 `AppCompatibilitiesMatchFixturesTest` ("one retained fixture", expected 2, was
  1). 0.27.0 had 65 in the same four groups; the 3 extra are tests that arrived in 0.28.0 (`FeedReelShapeFixtureTest`
  1, `PausedReelButtonsFixtureTest` 1, `ReactionPreviewFixtureTest` 1, all "an ABI went unchecked").
- Extension tests (JDK 25, temurin-25.0.5.1, 13.6 minutes): 7,133 run, 42 failed, 0 skipped. The 42 are exactly the
  known Windows failures under "Known problems" (same names as the 0.27.0 run); none is new.
  `ReelBatchTest.aFullQueueTakesOnlyWhatFitsAndTheRestJoinLater` passed.
- Test review: this delta is checksums, NOTICE and version only, so no Lynx test needed adding and none became
  redundant. Both Lynx tests (`ShareToChatsDeclarationTest`, `ReportProblemFormTest`) pass. Nothing was deleted.

Not tested: signed-in screens, any new switch (including the new Restart helper and the Instagram link handoff), the
32-bit build 707827136, a phone, an upgrade over an installed 0.27.0 build, the link-handling comparison of the 589
manifest.

## Upstream documentation that does not apply to this build

The upstream README, docs and CONTRIBUTING still point at upstream's own source and releases. For this build: add the
Lynx source (below), report at https://github.com/xhyxfxxc/lynx-patches/issues, there is no Hush Unpacker, and the
bundle is unsigned. Ignore README.md lines 4, 12-13, 25, 27, 35 (badge, Ko-fi, upstream release and add-source
links), 118 (Discussions), 151 (the release check reads upstream releases), 164 and 175-181 (upstream release
checksums and signing, Hush Unpacker), docs/help.md lines 3, 13, 55, 139, and CONTRIBUTING.md (upstream tracker and
release steps). Line numbers checked 2026-12-15 (three of them moved with 0.28.0: 149 to 151, 135 to 139, and the
checksum block grew to 175-181).

## Known problems that are not fixed

- Unit tests that fail on the Windows PC Lynx builds on (checked 2026-12-15, `:extensions:facebook:testDebugUnitTest`,
  JDK 25, 7,133 tests): FontFilePreferenceTest 13 (one is unstable), OwnFontFileTest 8, PushStateStoreTest 6,
  JavaCrashReportTest 6, OwnEmojiTest 3, SaveFailureCauseTest 2, MediaSaveTest 1, HeaderTextTest 1, DashJoinTest 1,
  ClearLogBufferPreferenceTest 1 (41 fail on JDK 21 too; the four Mp4JoinTest tests fail on JDK 21 only). All are file
  operations: Windows refuses to rename a file that is still open or mapped, a second `android.util.AtomicFile`
  write does not land, work files cannot be deleted. Not bugs on Android. A failure not on this list is new.
- `ReelBatchTest.aFullQueueTakesOnlyWhatFitsAndTheRestJoinLater` (timing test) failed once in the 0.26.0 full run,
  passed alone and in the 0.27.0 and 0.28.0 runs: unstable. If it fails again in a full run, look at it first.
- Upstream issue 727 (new since 0.28.0): on accounts that already have Facebook's newer Menu, Hushfacebook adds no
  row to the Menu. The settings are still reachable by long-pressing Facebook's icon. Fixed upstream on main after
  0.28.0, not in this build.
- Open upstream issues on 0.27.0 that upstream's 0.28.0 changelog says it fixed (not tested by Lynx, no signed-in
  test): 612 (restart "isn't responding"), 685 (AMOLED colour check on 32-bit), 686, 688. Still open and not
  re-checked: 698, 702 and 703 (cosmetic or feature gaps), 664 (a login error, not version specific, not reproduced).
  Reported against 0.26.0 and earlier, not re-checked: 648 (Double tap to skip does not skip forward on Reels), 614,
  551, 552, 528 (a crash at launch with Android 17; the pack pauses itself after three crashes in a minute), 505.
  Upstream 734, 733 and 731 were opened after 0.28.0 (none a P0).
- Sign-in can loop on accounts that have a passkey (upstream issue 273): remove the passkey in Accounts Center, sign
  in, then add it again.
- The re-signed Facebook accepts its own signing key in place of Meta's for the Meta apps on the phone, so it is
  only as private as the key Morphe Manager signs with. Keep that key private.

## How to build

In Git Bash, from this folder (needs JDK 21, the Android SDK and a GitHub token that can read packages):

    export JAVA_HOME="C:/Users/thoma/.jdks/temurin-21.0.13" ANDROID_HOME="C:/Users/thoma/Android/Sdk"
    export GITHUB_ACTOR=xhyxfxxc GITHUB_TOKEN="$(gh auth token)"
    ./gradlew :patches:generatePatchesList :patches:buildAndroid -Pversion=0.28.0-lynx.1 --no-daemon

The bundle is `patches/build/release/patches-0.28.0-lynx.1.mpp` (unsigned; the copy in `patches/build/libs` is an
intermediate file). Built inside the Lynx repository it says its source state is "unknown". The build also changes the
version line of the tracked `patches-list.json`; restore it with `git checkout -- patches-list.json`.

## How to add it to Morphe Manager

On the phone: Sources, plus, paste

    https://raw.githubusercontent.com/xhyxfxxc/lynx-patches/main/packs/facebook/patches-bundle.json
