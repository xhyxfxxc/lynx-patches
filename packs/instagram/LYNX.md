# HushGram (Lynx build)

## Status

Lynx version 0.0.26-lynx.1 was prepared on 2026-12-17 by the scheduled upstream check, which publishes it once its
gates pass (this file is the release note). It replaces the published 0.0.24-lynx.1 (the version Morphe Manager gets
from the Lynx source). The review found nothing that stops a release (see "What the review found"). Upstream moved
to a new Instagram build, so the bundle now fits Instagram 459.0.0.47.68, build 386513489, and no older one.
Requirements: Morphe Manager 2.11.0 or newer (Morphe Desktop 2.7.0 or newer), because the bundle is built for
morphe-patcher 2.9.0. Install Instagram 459.0.0.47.68 before you patch (see "What you need").

## What this is

A set of patches for the Instagram app (com.instagram.android), for use with Morphe. It is HushGram 0.0.26
by SysAdminDoc (https://github.com/SysAdminDoc/HushGram, commit b7498a4), with small changes by Lynx (listed
below). It was written for Instagram 459.0.0.47.68 (arm64-v8a, build 386513489) and only that version: 457 and 458
are no longer supported. Lynx version: 0.0.26-lynx.1 (it replaces 0.0.24-lynx.1).

Terms: a "patch" runs on your PC when you patch the app and rewrites it. The "extension" is the Java code
added to Instagram that runs inside it. A "bundle" (.mpp) is the built pack that Morphe applies. A "switch" is
an on/off setting in HushGram's own settings screen inside Instagram.

## What you need

- Instagram 459.0.0.47.68, build 386513489, from APKMirror: the bundle labelled arm64-v8a, 480-640dpi,
  Android 9.0+. The patches refuse any other Instagram version, so a Play Store update that is newer than this
  one cannot be patched until a new HushGram arrives. Uninstall the Play Store Instagram first (the patched app is
  signed with another key, so it cannot go over it, and uninstalling signs you out).
- Morphe Manager 2.11.0 or newer on the phone. This pack is built for a newer patching engine (morphe-patcher
  2.9.0) than 0.0.24 was (2.8.2), so a Manager older than 2.11.0 will not take it (it asks for an update instead
  of patching).
- Morphe Desktop 2.7.0 or newer if you patch on a PC. An older Desktop refuses this bundle.

## What is new for you in 0.0.26

Upstream released 0.0.25 on 2026-12-13 and 0.0.26 on 2026-12-15 (Lynx skipped 0.0.25, so this covers both). The pack
now has 217 patches (one new), 212 of them in the default selection. Nothing was removed or renamed, and no default
was changed. Nearly every new feature is a switch that starts off, so a freshly patched Instagram looks the same
until you turn something on.
- 0.0.26 itself only moves the pack to Instagram 459 (the one build above).
- 0.0.25 has 39 new features, mostly off by default, and 41 fixes. The main additions: one new patch, "Swipe through
  liked reels" (a reel opened from Likes swipes on through the other reels in order; its switch starts off); no
  menu on a long press of a reel; endless carousels (a swipe past the last picture goes back to the first); a menu
  order you choose for post, reel and story menus; hide the colored rings around highlights; scrub through
  stories by sliding along the bottom; a Highlight cover and details view; "Don't suggest in the reel menu";
  "Lock these settings" that can open with your fingerprint, face or a HushGram PIN; and "Reset all settings" on
  the backup page, with Undo.
- Fixes include topic search (upstream issue 1068: a hashtag or topic typed in Search showed only Accounts while
  "Hide Meta AI in search" was on, which was the problem we listed for 0.0.24; it is fixed now), Following showing
  two posts and then a Find Facebook friends card when the feed switches took most of a page out, a reel's long
  press sheet popping up by itself after a swipe, and the memory growth of "Reel buttons in a row" (partly).
- Saving a video now picks the best quality that Instagram offers. HushGram's own settings now come in Russian and
  Ukrainian. "Stop the analytics upload alarm" (Battery) is renamed "Skip the upload wake-up"; it does the same.

## Why it is here

Someone else wrote this pack. Lynx keeps a reviewed copy of the source here and builds the bundle from it
with Lynx CI, not from the author's own download. This is not the original and its author has not endorsed
it. The licence is GPL-3.0 (see LICENSE and NOTICE).

## What Lynx changed

The same six changes as in 0.0.22 to 0.0.24. Each was checked in the files after the merge of 0.0.26 (file:line):
1. Report a problem and the About "Source code and issues" row now go to Lynx, not to the original author.
   Report a problem opens a new issue on https://github.com/xhyxfxxc/lynx-patches/issues/new with the versions,
   the phone and the switches that are on filled into the Lynx bug form. The source row opens
   https://github.com/xhyxfxxc/lynx-patches/tree/main/packs/instagram. The Ko-fi support link is untouched.
   Files: settings/ReportProblemForm.java:35 (repository), :38 (issues address), :45 (form);
   settings/HushgramPreferenceFragment.java:236 (source address); tests ReportProblemFormTest.java:32,
   SupportRowSettingsTest.java:135, :189 and :213.
2. The seek bar preview strip (the small pictures when you drag a reel's bar) now uses the same address check
   as the other save paths, so it is not refused behind a VPN or proxy. Still only Meta's media servers, only
   HTTPS. File: download/SeekSprites.java:62 (one line, MediaSave.policyFor).
3. The pack says it is a modified version, as the licence asks: the bundle is named "HushGram (Lynx build)",
   its source, website and contact point at Lynx, the author reads "SysAdminDoc, modified by xhyxfxxc", and
   NOTICE starts with a Lynx section above the unchanged original text (it now names HushGram 0.0.26). Files:
   patches/build.gradle.kts:700 (name), :702 (source), :703 (author), :704 (contact), :705 (website);
   NOTICE lines 1 to 8.
4. Build only: the extension tests wanted .github/ISSUE_TEMPLATE/bug_report.yml inside this folder, which the
   import leaves out. The test input now points at the Lynx repository's own form two folders up (and does not
   fail when it is missing). Nothing in the bundle changes. File: extensions/instagram/build.gradle.kts:1500.
5. This file (LYNX.md). Our test ReportProblemFormTest (from line 32) checks the field names against the Lynx
   form, and L10nCatalogTest.java:54 carries the Lynx source address.
6. Build only: the dependency checksum list also accepts the Linux build of the Android resource tool aapt2
   (Google's own checksum), because upstream builds only on Windows. File: gradle/verification-metadata.xml,
   lines 537 to 539 (aapt2 9.1.0, from before) and lines 548 to 550 (aapt2 9.5.3, new for 0.0.26: the value
   fa1014cb...d08f, the same one the Facebook and Threads packs carry). On 2026-12-17 two more checksums that the
   Linux CI build needs were added (bc-jdk18on-bom 1.80.2 .module and guava-parent 33.8.0-jre .pom), both equal to
   the SHA-256 that Maven Central publishes for the file.
0.0.26 needed that one new Lynx change (the aapt2 9.5.3 line in change 6) and the NOTICE version in change 3.
No upstream default was changed. packs.json says 0.0.26-lynx.1, and the build wrote the same version into
patches-list.json (v0.0.26-lynx.1), which stays in the repository.

## New in 0.0.26: what the review found

Nothing critical and nothing high. No new web address the pack talks to, no new permission, no new component
other apps can reach, no code loaded at run time, no Gradle plugin or repository added (the build tool moved to
Gradle 9.9.4 and the Morphe plugin to software.morphe.patches 2.3.1, both checked against their publishers).
Worth knowing:
1. The Gradle wrapper (9.9.4) and its checksums equal Gradle's published values. The Morphe patches plugin changed
   its group name (app.morphe.patches to software.morphe.patches, version 2.3.1, same publisher). Its jar in the
   build cache has the SHA-1 that the Gradle Plugin Portal publishes and the SHA-256 in the build's own metadata.
   The patcher is morphe-patcher 2.9.0 (checksum matches the Threads and Facebook packs' publisher-checked one).
2. One new patch, "Swipe through liked reels", is in the default selection but its switch starts off. All 29 new
   settings in the extension start off (the review read them all; this one was re-checked in the code). Nothing
   was found that sends data off the phone: the review searched the added extension lines for network, socket,
   web view, code loading, cookie and token calls and found none, and no new web address in the translation
   tables.
3. The patches have new anchors that a different Instagram build could break (Swipe through liked reels, Seek bar
   on stories, Font, Story text fonts and Clean up Reels): a reviewer suspected they would fail on 459. They all
   apply on 459 (see "What was tested"), so the suspicion did not come true.
4. Things that changed without a switch, and that you may notice (the cons):
   - HushGram's own PIN dialogs no longer block screenshots. Upstream removed the "no screenshots" flag from them
     (discussion 1085) because it left Instagram's screenshots black afterwards; the digits are still hidden, but
     the PIN prompt itself can now be captured (direct/PinLock.java:560).
   - The Following feed now asks Instagram for its next page by itself after a filtered page comes back short
     (up to 3 times in a row, up to 10 while the list sits at its end). It is Instagram's own request, made the way
     Instagram makes it when the loading row comes into view (feed/HomeNextPage.java:83 and :86, the two caps), but
     Instagram could notice the extra requests.
   - A "Don't suggest" tap in the reel menu is remembered for 15 seconds, so a "Not interested" tapped on another
     reel within those 15 seconds can turn into "Don't suggest this account"
     (download/ReelDontSuggest.java:40). Both rows only act on your own tap through Instagram's own handlers.
   - Restoring a settings file puts back to default every setting that the file leaves out, where it used to keep
     what you had changed since (upstream's 0.0.25 changelog, #1091).
   - Smaller: a feature that reads the tapped reel (liked grid) may walk the screen for up to 250 ms on a tap (its
     switch is off); a font lookup keeps a negative cache; a blur check runs once for 100 ms (switch off).
5. Lynx's own changes (the six above) are all still in place; the new code did not touch them.

## What was reviewed and what was not

The update was reviewed by reading the source (no run) on 2026-12-17 by three reviewers (the extension, the
patches, and tests, scripts, docs and upstream issues) plus the lead's own re-check of the build files, the checksum
claims and the network and code-loading search over the added lines. The review file is local
(upstream-src/_audit/hushgram-v0.0.26-review.md, not in git). Not reviewed line by line: the 810 files of the merge
are mostly new translations and tests (searched for risky calls only), and the bodies of the tests.

## What was tested

Everything below was done on 2026-12-17 by the scheduled check (nobody at the PC, no phone, no signed-in account).
The evidence files are in C:/Users/thoma/Morpheapp/out/instagram/lynx-0.0.26/ (local, not in git).
- The Instagram app file: APKMirror's Instagram 459.0.0.47.68 (arm64-v8a, 480-640dpi, Android 9.0+, 10 feature
  splits), 323,313,904 bytes, SHA-256 13ba5424af4c64d51105bedc607bf73d2310db41238ea6aa12df3e3f5daf2876, both equal
  to the values on APKMirror's page. aapt2 reports package com.instagram.android, version 459.0.0.47.68, version
  code 386513489. All 13 APKs inside verify with apksigner and carry Instagram's own certificate (SHA-256
  5f3e50f4...e305, and the rotated key 3a10c50c...c014 the pack also accepts), the same as the 457 file.
- Build: ./gradlew :patches:generatePatchesList :patches:buildAndroid -Pversion=0.0.26-lynx.1 --no-daemon with
  JDK 21: BUILD SUCCESSFUL in 4 min 35 s with dependency verification on, and the bundle check passed (217
  patches, all three code parts non-empty). Bundle patches-0.0.26-lynx.1.mpp, 15,466,636 bytes, SHA-256
  e3ad1d7a90688b0f92f802ee765af947b06fa06b5a7cbb2818532536b22763e2 (the working tree was not committed yet, so its
  build stamp is 0; a clean build differs only in META-INF). The build rewrote the version line of
  patches-list.json to v0.0.26-lynx.1 and nothing else. Gradle plugin jar (morphe-patches-gradle-plugin 2.3.1):
  SHA-1 34ed82670b37fe481c4b0979955f4d3bc6f1f1ac (equals the Plugin Portal's) and SHA-256 5a581860...6f6a (equals
  the metadata).
- Validate (Morphe Desktop 2.7.0, original Instagram 459.0.0.47.68 build 386513489): 212 patches applied, 0
  failed (the default selection; 5 patches are off by default). Against the 0.0.24-lynx.1 build exactly one was
  added and none lost: Swipe through liked reels. With "GmsCore support" switched on as well: 213 applied, 0
  failed. The two notes that the 0.0.24 build printed (Clean up Reels clear mode, and "Find the reel you came from"
  finding no is_active_trial getter) did not appear this time. This proves the patches fit this build, not that
  every feature works.
- Web names in the bundle (against 0.0.24-lynx.1, both the built bundle and the released file): none added, none
  removed (17 web addresses and 20 bare names, as before).
- Static checks on the patched app: against the original 459, only the three advertising ID permissions are gone
  and none was added; the only new components are the nine disabled launcher icons (exported, but switched off,
  as in 0.0.24) and the BackgroundPlayService, which is not exported. Against the patched 0.0.24 app there is no
  permission difference (83 entries each); the 17 components added and 14 removed are exactly those that Instagram
  459 itself added and removed against 457 (10 URL handler activities moved to a new package name, 4 new URL
  handler activities, 3 new non-exported helpers; removed: a selfie screen, the Basel share handler and its alias,
  the disabled Threads content provider), and three changed filters, all from 459. No new exported component:
  120 exported in the patched app (123 before), 111 in the original 459 plus the nine disabled icons. The network
  security config is identical in the original 459 and the patched app. With "GmsCore support" on, the only
  change is the push permission com.google.android.c2dm.permission.RECEIVE swapped for
  app.revanced.android.c2dm.permission.RECEIVE (as before).
- Unit tests: extension tests on JDK 25 (34 min 32 s): 853 classes, 16,637 tests, 5 failed, 5 skipped.
  The five skipped are the same as in 0.0.24 (ffmpeg or ffprobe is not installed here for MkvJoinTest, Mp4JoinTest
  twice and VideoMetadataTest.ffprobeReadsThePostTime[30]; DataUseTest.linksAreNotFollowed, because this PC cannot
  make symbolic links). Failed: the two known ones (HushgramPauseTest
  anExceptionSwallowedOffTheMainThreadPutsTheReportBack[30] and [37], see Known problems) and three more that are
  not on that list: FontsTest.aFileThatIsNotAFontLoadsNothing[37] (a new upstream test; the font file it just
  read cannot be deleted on Windows while still held, and it fails again when run alone),
  ChatHeaderFitTest.aNarrowPhoneDotsMoreWhileASeenIsHeld[37] and
  ViewingHistoryTest.aTimeLimitDropsWhatsOlderAndKeepsMoreThanFiveHundred[30], which failed in the full run and
  passed when those classes were run alone (timing or order, suspected, not reproduced). Patches tests on JDK 21
  (12 min 12 s): 483 classes, 4,224 tests, 2 failed, 1,097 skipped. The skipped ones are fixture tests: they read
  Instagram 459 builds from HUSHGRAM_FIXTURE_DIR, which is not set, so they skip. The two failures are fixture tests
  that fail instead of skipping when it is not set: ReelDontSuggestFixtureTest.noExtensionFailsTheFind and
  SearchDateButtonFixtureTest.noExtensionFailsTheFind (their assertThrows gets the skip signal, an
  AssumptionViolatedException, instead of the PatchException it expects; an upstream test mistake, not a pack
  problem; not tried with the fixtures present). Test review: no Lynx test was added, changed or removed, because
  the Lynx changes of this version are data and notes. Upstream added 38 test files and deleted two
  (OriginNoticeMirrorsTest and ReadmePatchNamesTest); none of that covers what Lynx tests, so ReportProblemFormTest,
  SupportRowSettingsTest, L10nCatalogTest and ProvenanceTest (1, 16, 12 and 8 tests) stay, and all pass. The five
  failing tests are not deleted: a failing test is not a redundant one.
- Emulator start-up test (tools/emu_smoke.py, Android emulator, no account on it): PASS. The original Instagram
  459.0.0.47.68 and the patched 0.0.26-lynx.1 bundle both installed, ran and showed the same signed-out first
  screen ("Join Instagram", Get started, I already have a profile), with 0 fatal errors, 0 "not responding"
  reports and 0 class-loading errors; the patched app logged 6 patch lines, so the patch code loaded.

## What was not tested

Nobody was signed in, so the feeds, HushGram's settings screen and every new feature were not tried on a device, and
no phone was used. The fixture tests were not run (they read three builds of Instagram 459, one per processor type,
and only the arm64-v8a one is on this PC); the 32-bit (armeabi-v7a) and x86 builds were not tried at all (the
bundle names them, but this PC has no file for them). The adb help for Instagram links (Known problems) was only
checked against the 459 manifest. The upstream reports on 0.0.26 listed below were not reproduced.

## Upstream documentation that does not apply to this build

The upstream README, CONTRIBUTING and docs describe the original author's own releases. For this build: add
the Lynx source (below) and report problems at https://github.com/xhyxfxxc/lynx-patches/issues. Ignore
README.md line 27 (says the latest release is v0.0.25; the badge on line 4 says 0.0.26), lines 36 and 42 (upstream
add-source and release downloads), line 375 (upstream bug forms and Discussions), "Verify a download" from line 401
(checksums of upstream's release; the Lynx bundle is unsigned) and CONTRIBUTING.md (upstream tracker and release
steps).

## Known problems that are not fixed

- Instagram links from other apps may open in the browser or in another Meta app. Cause: Android opens a web
  address in an app only when the website names the app's signing key (link verification), and instagram.com
  names Meta's key, so a re-signed Instagram fails the check. Meta apps that stay verified on the phone (for
  example Meta App Manager or Messenger) can then hold the addresses, or the browser opens them. The addresses
  in the 459 manifest's verified link filters (the same as in 457, checked on 2026-12-17) are: instagram.com,
  www.instagram.com, applink.instagram.com, familycenter.instagram.com, aistudio.instagram.com, ig.me, instagr.am,
  m.instagram.com, help.instagram.com, about.instagram.com, familycenter.meta.com (path
  /approval/confirm_info_proto/), and for the app's own login paths www.facebook.com and m.facebook.com
  (/ig/login_via/app/, /lva/i/a/, /unified/login_via/app/) and instagram.com (/login_via/app/), and facebook.com
  (/spotify-login-callback, for Spotify sign-in). Fix for the two main addresses, from a PC with adb (Android's
  platform tools) and USB debugging on, Android 12 or newer; it takes only those addresses away from the other app:
  1. See who holds them (the app listed under VERIFIED is the one Android uses):
     adb shell pm get-app-link-owners --user 0 instagram.com www.instagram.com
  2. Take them from that app (3 means denied; Meta App Manager is com.facebook.appmanager, Messenger
     com.facebook.orca, the official Instagram com.instagram.android):
     adb shell pm set-app-links --package com.facebook.appmanager 3 instagram.com www.instagram.com
  3. Give them to the patched Instagram (2 means approved; use its package name if you installed it next to
     the original): adb shell pm set-app-links --package com.instagram.android 2 instagram.com www.instagram.com
  4. Check. The last line should start with com.instagram.android/ :
     adb shell cmd package resolve-activity --brief --user 0 -a android.intent.action.VIEW -c android.intent.category.BROWSABLE -d https://www.instagram.com/instagram
  An update of the other app, or Instagram patched with a different key, can undo it: run the commands again.
  To give an app its addresses back: adb shell pm reset-app-links <package>, then
  adb shell pm verify-app-links --re-verify <package>. NOT TESTED for Instagram on a device: it is modelled on
  the Facebook pack's help (packs/facebook/docs/help.md, tried on a Galaxy S26 Ultra with Facebook 588 on
  2026-11-26), where the same commands worked for Facebook. On that phone Meta App Manager held
  www.instagram.com (seen, not changed). Also note: in the original 459 manifest the real link handler
  (UrlHandlerLauncherActivity) and its aliases are declared android:enabled="false" and no HushGram patch
  touches them, so whether Instagram switches them on at run time, and so whether step 4 shows Instagram, is
  not known. instagr.am and m.instagram.com go through such an alias.
- Open upstream reports on 0.0.26, not reproduced by Lynx and not fixed here: 1193 (a native crash in the feed on
  Android 17), 1192 (carousel posts show empty after the second page; reported on a Galaxy S25 Ultra with about 150
  switches on), 1175 (Back from an Activity closes the app), and several drawing or layout bugs of switches that
  start off (1187, 1183, 1181, 1179, 1174).
- Memory: upstream issue 1065 (memory keeps growing with "Glass tab bar" or "Reel buttons in a row" on) is partly
  fixed in 0.0.25 (the swiped-past reels of "Reel buttons in a row" are no longer kept) and still open. Both
  switches are off by default; keep them off. The glass tab bar also has drawing bugs open upstream (issues 1057,
  1100, 1083 and 1062; not rechecked for 0.0.26); the glass switches are all off by default.
- Bugs found by reading the 0.0.24 opt-in code (all off by default, none reproduced, none fixed, to keep our
  difference from upstream small; not rechecked for 0.0.26): "Whole story in the story menu" may keep pages in
  memory (suspected); "Hide reels you've seen" keeps its list of 3000 reel numbers in private storage after you
  switch it off; "Select all in Your activity" adds a listener on every screen and searches the view tree every
  400 ms even with the switch off (always on, a small battery cost), and with the switch on it taps up to 20,000
  tiles by accessibility clicks; the Reels filters ask Instagram for its next page when they empty a page (at most
  8 in a row per 30 seconds), which Instagram could notice; "Follow dates in your lists" can hold a lock while the
  main thread waits for it, and "Favorite comment GIFs" reads files on the main thread (both can make the screen
  stutter); the Reels window buttons register a receiver without the not-exported flag below Android 13; "Match the
  video's frame rate" watches every window on Android 15 and newer even with its switch off; a resumed download
  whose server does not state the total size skips the size check; "Skip the follow review" and the hidden-chats
  scroller click or page by themselves.
- Found by the 0.0.24 review, not fixed, none proven: ViewerChat looks up a local value with .single() outside its
  error guard, so seven features that depend on it could stop together if Instagram changes that code (low);
  "Save chat photos and videos" offers no Save for a photo or video that "Keep in chat" kept (by design: a one-time
  photo is never saved), and a reviewer suspects it can also miss a normal one (low).
- Facebook sign-in: 0.0.22 changed it (it goes through the browser, upstream issue 760); not confirmed by the
  reporter, not tested by Lynx. Sign-in problems 240 (a right password is refused) and 440 are still open.
- Upstream reports: 831 ("Record calls" closes the app) was closed without a fix, 0.0.23 turns Record calls off
  after a crash; 911 (battery heat on a clone) is open. Older ones listed for 0.0.22 and not rechecked since: 805
  (black bar on reels with Clear mode and 3-button navigation), 791 (reels stuck on the first frame after
  returning to the Reels tab), 777 (reels keep the screen awake), 813 (a one-time photo vanishes), 749 (chat
  jitter with "Glass in chats" on).
- "Hide reels by caption words" (off by default) saves two settings to the phone's storage each time a new item
  is hidden, so the screen can stutter when many items match (suspected from the code, not reproduced).
- The pack makes the re-signed Instagram accept its own signing key in place of Meta's ("Restore trust on
  re-signed builds", always on). It is only as private as the key Morphe Manager signs with: do not share it.
- Meta can detect patched builds and has restricted accounts (upstream issues 317, 405, 615, closed without a
  root cause). All "ghost" style switches (anonymous story views, hidden typing) start off. Try a spare account.
  Still true: "GmsCore support" is off by default (leave it unselected unless you run microG-RE); "Ask for VP9
  instead of AV1" is off by default (leave it off); "Record calls" is off by default (recording a call can need
  everyone's consent, and in New South Wales it generally does); "Hide notifications by type" keeps one sample line
  (up to 120 characters) for each of up to 80 kinds of notification in the app's private storage, never exported
  or uploaded (on by default, local only).
- Chat history tools (off by default) can freeze the screen on a very long chat (suspected, not proven). Chat
  export (off by default) writes the chat as plain text into the shared Download folder; "Select messages" in it
  can also copy or share chosen messages. Copy text (off by default) sends a screenshot of a reel or story to
  Google Lens. "Translate caption", Lens and "Open with" hand text or a file to another app when you tap them.
  All were left in as upstream wrote them.
- Unit tests that fail on this Windows PC (checked 2026-12-17; extension on JDK 25, patches on JDK 21):
  HushgramPauseTest `anExceptionSwallowedOffTheMainThreadPutsTheReportBack[30]` and `[37]` (known since 2026-11-28, on
  JDK 21 and JDK 25 alike, so not a JDK issue); FontsTest `aFileThatIsNotAFontLoadsNothing[37]` (new in 0.0.25: the
  temp file cannot be deleted while Fonts.load holds it, a Windows file lock); ChatHeaderFitTest
  `aNarrowPhoneDotsMoreWhileASeenIsHeld[37]` and ViewingHistoryTest
  `aTimeLimitDropsWhatsOlderAndKeepsMoreThanFiveHundred[30]` (failed once in the full run, passed alone: flaky,
  suspected); ReelDontSuggestFixtureTest and SearchDateButtonFixtureTest `noExtensionFailsTheFind` (new; they fail
  instead of skipping when HUSHGRAM_FIXTURE_DIR is not set). The patches' other tests pass; the fixture tests
  (1,097) are skipped here because the Instagram 459 builds they read are not all on this PC.

## How to build

In Git Bash from this folder (needs JDK 21, the Android SDK and a GitHub token with read:packages):

    export JAVA_HOME="C:/Users/thoma/.jdks/temurin-21.0.13" ANDROID_HOME="C:/Users/thoma/Android/Sdk"
    export GITHUB_ACTOR=xhyxfxxc GITHUB_TOKEN="$(gh auth token)"
    cd packs/instagram
    ./gradlew :patches:generatePatchesList :patches:buildAndroid -Pversion=0.0.26-lynx.1 --no-daemon

The bundle is written to patches/build/release/patches-<version>.mpp and is unsigned. The build rewrites the
version line of patches-list.json to the build version (the repository keeps v0.0.26-lynx.1). The build stops on
files git does not know yet, so add any new file under packs/instagram to git first. Tests, if wanted: the
extension's on JDK 25, as upstream asks (JAVA_HOME=C:/Users/thoma/.jdks/temurin-25.0.5.1):
./gradlew :extensions:instagram:testDebugUnitTest --no-daemon (about 35 minutes), and the patches' on JDK 21:
./gradlew :patches:test --no-daemon (about 12 minutes). The bundle itself is always built with JDK 21.

## How to add it to Morphe Manager

On the phone: Sources, plus, paste

    https://raw.githubusercontent.com/xhyxfxxc/lynx-patches/main/packs/instagram/patches-bundle.json
