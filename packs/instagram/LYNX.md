# HushGram (Lynx build)

## What this is

A set of patches for the Instagram app (com.instagram.android), for use with Morphe. It is HushGram 0.0.23
by SysAdminDoc (https://github.com/SysAdminDoc/HushGram, commit 97dbe27), with small changes by Lynx (listed
below). It was written for Instagram 457.0.0.55.73 (arm64-v8a, build 386314341) and only that version. Lynx
version: 0.0.23-lynx.1.

Terms: a "patch" runs on your PC when you patch the app and rewrites it. The "extension" is the Java code
added to Instagram that runs inside it. A "bundle" (.mpp) is the built pack that Morphe applies. A "switch" is
an on/off setting in HushGram's own settings screen inside Instagram.

## What you need

- Instagram 457.0.0.55.73, build 386314341, from APKMirror: the bundle labelled arm64-v8a, 480-640dpi,
  Android 9.0+. The patches refuse any other Instagram version. Uninstall the Play Store Instagram first (the
  patched app is signed with another key, so it cannot go over it, and uninstalling signs you out).
- Morphe Manager 2.8.0 or newer on the phone. This pack is built for a newer patching engine (morphe-patcher
  2.6.0) than 0.0.22 was, so Manager 2.6.0 and 2.7.x will not take it.
- Morphe Desktop 2.4.0 or newer if you patch on a PC. Desktop 2.3.0 refuses this bundle.

## What is new for you in 0.0.23

The upstream release (2026-11-30) lists 102 new features, 80 bug fixes and 15 improvements. The pack now has
212 patches (15 new), 207 of them in the default selection. Nothing was removed, renamed or switched on for
you. Nearly every new feature is a switch that starts off, so a freshly patched Instagram looks the same until
you turn something on. The main additions:
- Comments: zoom a comment photo, open a comment GIF full screen, favorite comment GIFs, do not open the reply
  bar when you tap a comment, translate comments automatically, copy links from chat buttons, and Back closes
  a comment photo without closing the comments.
- Reels: reel buttons in a row, your own picture as the like heart, hide the cover before a reel plays, hide
  reels you have already seen, a seek bar right above the gesture line, hide captions, blocked words as
  regular expressions.
- Stories and Home: hide stories you have watched, move the story controls off the story, hide lives in the
  Stories tray, mark a story seen when you like or reply, story rings on saved posts.
- Other: select all in "Your activity", Primary and General tabs in messages, block likes, replies and posts
  in Ghost mode, hide posts when you block someone, keep HDR on photo and video uploads, a glass app icon (a
  ninth launcher icon), tint colors for the glass tab bar.
- Bug fixes include the few-views Reels filter that could empty the Reels tab (upstream reports 921 and 934;
  upstream says fixed, not checked by Lynx), a lost seek position (938), and reports 827 and 829.

## Why it is here

Someone else wrote this pack. Lynx keeps a reviewed copy of the source here and builds the bundle from it
with Lynx CI, not from the author's own download. This is not the original and its author has not endorsed
it. The licence is GPL-3.0 (see LICENSE and NOTICE).

## What Lynx changed

The same six changes as in 0.0.22. Each was checked in the files after the merge of 0.0.23 (file:line):
1. Report a problem and the About "Source code and issues" row now go to Lynx, not to the original author.
   Report a problem opens a new issue on https://github.com/xhyxfxxc/lynx-patches/issues/new with the versions,
   the phone and the switches that are on filled into the Lynx bug form. The source row opens
   https://github.com/xhyxfxxc/lynx-patches/tree/main/packs/instagram. The Ko-fi support link is untouched.
   Files: settings/ReportProblemForm.java:35 (repository), :38 (issues address), :45 (form);
   settings/HushgramPreferenceFragment.java:223 (source address); tests ReportProblemFormTest.java:32,
   SupportRowSettingsTest.java:133, :170 and :193.
2. The seek bar preview strip (the small pictures when you drag a reel's bar) now uses the same address check
   as the other save paths, so it is not refused behind a VPN or proxy. Still only Meta's media servers, only
   HTTPS. File: download/SeekSprites.java:62 (one line).
3. The pack says it is a modified version, as the licence asks: the bundle is named "HushGram (Lynx build)",
   its source, website and contact point at Lynx, the author reads "SysAdminDoc, modified by xhyxfxxc", and
   NOTICE starts with a Lynx section above the unchanged original text (it now names HushGram 0.0.23). Files:
   patches/build.gradle.kts:695 (name), :697 (source), :698 (author), :699 (contact), :700 (website);
   NOTICE lines 1 to 9.
4. Build only: the extension tests wanted .github/ISSUE_TEMPLATE/bug_report.yml inside this folder, which the
   import leaves out. The test input now points at the Lynx repository's own form two folders up (and does not
   fail when it is missing). Nothing in the bundle changes. File: extensions/instagram/build.gradle.kts:1505.
5. This file (LYNX.md). Our test ReportProblemFormTest (from line 32) checks the field names against the Lynx
   form, and L10nCatalogTest.java:54 carries the Lynx source address.
6. Build only: the dependency checksum list also accepts the Linux build of the Android resource tool aapt2
   (Google's own checksum), because upstream builds only on Windows. File: gradle/verification-metadata.xml,
   lines 348 to 350.
0.0.23 needed no new Lynx change, and no upstream default was changed. Only the version moved (packs.json:
0.0.23-lynx.1, and the NOTICE line).

## New in 0.0.23: what the review found

Nothing critical and nothing high. No new web address the pack talks to, no new permission, and no new
component other apps can reach except one more disabled launcher icon. Worth knowing:
1. "Ask for VP9 instead of AV1" (off by default, leave it off). It can ask Instagram's own website, logged
   out, for a VP9 copy of a post or reel. In 0.0.23 it does so for any video that runs at 30 frames per second
   or less (before: only AV1 ones), and it now introduces itself as desktop Chrome on Windows instead of Chrome
   on Android. It sends the public post's number and reads no account cookie or sign-in token. The server is
   still Instagram's. Instagram may dislike a browser lookalike, which is why it stays off.
2. "GmsCore support" is new and off by default (the one new patch that is not in the default selection). It is
   made for phones that run microG-RE instead of Google Play services: it makes Instagram see another package
   name and certificate, forces "available", reroutes DroidGuard and SafetyNet calls and swaps Google's push
   permission (com.google.android.c2dm.permission.RECEIVE) for microG-RE's. Leave it unselected unless you run
   microG-RE: on a normal phone it does nothing useful and changes how the app identifies itself. Lynx applied
   it once to check that it fits: it applies, and the manifest changes only that one permission.
3. A ninth launcher icon (glass) was added to "Pick the app icon". Like the eight before it, it is disabled
   until you pick it in settings.
4. Two new settings start on: "Back closes the comment photo", and "Mark a story seen when you like or reply",
   which does nothing unless anonymous story viewing is on (it is off). The other 112 of the 114 new settings
   start off or blank. "Hide ads" now also removes the shop and ad card above comments (on by default). After
   a seek, a reel's saved seek position is cleared (always on, upstream issue 938).
5. Nothing new is sent off the phone. What the new features keep stays in the app's private storage: seen reel
   numbers (the last 3000), favorite comment GIFs, chat group names, follow dates. None of it is uploaded or put
   in the diagnostic report. The reviewers found no text aimed at an AI or a reviewer.
Still true from 0.0.22: "Record calls" is off by default (with it on, a Record button saves the voices of a
call as an audio file; recording a call can need everyone's consent, and in New South Wales it generally does).
For "Hide notifications by type", HushGram keeps one sample line (up to 120 characters) for each of up to 80
kinds of notification, in the app's private storage, never exported or uploaded (on by default, local only).

## What was reviewed and what was not

The update was reviewed by reading the source (no run) on 2026-11-30 by four reviewers plus the lead's own
re-check of the network, storage and new-file code. Verdict: safe to build. The review file is local
(upstream-src/_audit/hushgram-v0.0.23-review.md, not in git). Not reviewed line by line: about 150 small
modified patch files (searched for risky calls only), the bodies of the tests, and the translated texts (the
tables were checked for matching placeholders and web addresses: only instagram.com and example.com, plus one
translator credit link in ar.tsv). Lynx then built this source and applied the bundle to the original Instagram
457.0.0.55.73 with Morphe Desktop 2.4.0 and --validate. This proves the patches fit this build, not that every
feature works on a phone.

## Test results so far (2026-11-30)

- Build: ./gradlew :patches:generatePatchesList :patches:buildAndroid, BUILD SUCCESSFUL with dependency
  verification on. The checksums upstream added: morphe-patcher 2.5.0 and 2.6.0 match the SHA-256 that GitHub
  Packages publishes; the kotlinx-serialization 1.13.0 files match the hash of the file downloaded from Maven
  Central (Central publishes only .sha1, which matched too); the JitPack ones (ARSCLib, smali) have no
  publisher checksum.
- Validate (Desktop 2.4.0, original 457.0.0.55.73 build 386314341): 207 patches applied, 0 failed. Against the
  0.0.22-lynx.1 build exactly 14 were added and none lost: Back closes the comment photo; Block likes, replies
  and posts in Ghost mode; Copy links from chat buttons; Don't reply on comment tap; Hide posts when you block
  someone; Hide reels you've seen; Keep HDR on photo uploads; Keep HDR on video uploads; Open comment GIFs full
  screen; Primary and General tabs; Select all in Your activity; Story rings on saved posts; Translate comments
  automatically; Zoom comment photos. With "GmsCore support" switched on as well: 208 applied, 0 failed. Two
  warnings: the Clean up Reels clear-mode note (also in 0.0.22) and a new one from "Find the reel you came
  from": it found no "is_active_trial" getter on Media in this build, so that patch does not look for trial reels
  (it still applies).
- Static checks on the patched app: against the original 457, only the three advertising ID permissions are
  gone and none was added; the only new exported components are the nine disabled launcher icons
  (hushgram_glass is the new one) and the new service is not exported. Against the patched 0.0.22 app the
  difference is that one icon plus Instagram's own change from 456 to 457 (it moved 287 URL handler classes into
  other packages, added two and dropped five, no permission change). In the bundle, three web names are new:
  giphy.com and lm.facebook.com are text the code compares links with (no request is made to them), and h.ru is
  a false positive of the checking tool; the one name that went (p0.de) was the old false positive.
- Unit tests: extension tests on JDK 25 (33 minutes): 777 classes, 14,639 tests, 2 failed (the two known ones,
  see below), 5 skipped (ffmpeg or ffprobe is not installed here: MkvJoinTest, Mp4JoinTest twice,
  VideoMetadataTest.ffprobeReadsThePostTime[30]; DataUseTest.linksAreNotFollowed, because this PC cannot make
  symbolic links). Patches tests on JDK 21 (9 minutes): 444 classes, 3,775 tests, 0 failed, 975 skipped (all
  of them fixture tests: they need four builds of Instagram 457.0.0.55.73 in HUSHGRAM_FIXTURE_DIR and only the
  arm64 386314341 build is on this PC). No Lynx test was added or removed: there was no Lynx code change.
- Emulator start-up test (2026-11-30, tools/emu_smoke.py, Android 15 emulator, no account on it): PASS. The
  original Instagram 457.0.0.55.73 (build 386314341) and the patched 0.0.23-lynx.1 bundle both installed, ran
  and showed the same signed-out "Join Instagram" screen, with 0 fatal errors, 0 "not responding" reports and 0
  class-loading errors; the patched app logged 6 patch lines, so the patch code loaded. Not proved: nobody was
  signed in, so feeds, HushGram's settings screen and the new features were not tried on a device.

## Upstream documentation that does not apply to this build

The upstream README, CONTRIBUTING and docs describe the original author's own releases. For this build: add
the Lynx source (below) and report problems at https://github.com/xhyxfxxc/lynx-patches/issues. Ignore
README.md line 27 (v0.0.22 and 197 patches, upstream links; upstream has not updated it), lines 36 and 42
(upstream add-source and release downloads), line 366 (upstream bug forms and Discussions), "Verify a
download" from line 392 (checksums of upstream's release; the Lynx bundle is unsigned) and CONTRIBUTING.md
(upstream tracker and release steps).

## Known problems that are not fixed

- Instagram links from other apps may open in the browser or in another Meta app. Cause: Android opens a web
  address in an app only when the website names the app's signing key (link verification), and instagram.com
  names Meta's key, so a re-signed Instagram fails the check. Meta apps that stay verified on the phone (for
  example Meta App Manager or Messenger) can then hold the addresses, or the browser opens them. The addresses
  in the 457 manifest's verified link filters are: instagram.com, www.instagram.com, applink.instagram.com,
  familycenter.instagram.com, aistudio.instagram.com, ig.me, instagr.am, m.instagram.com, help.instagram.com,
  about.instagram.com, familycenter.meta.com (path /approval/confirm_info_proto/), and for the app's own login
  paths www.facebook.com and m.facebook.com (/ig/login_via/app/, /lva/i/a/, /unified/login_via/app/) and
  instagram.com (/login_via/app/), and facebook.com (/spotify-login-callback, for Spotify sign-in). Fix for the two main addresses, from a PC with adb (Android's platform
  tools) and USB debugging on, Android 12 or newer; it takes only those addresses away from the other app:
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
  www.instagram.com (seen, not changed). Also note: in the original 457 manifest the real link handler
  (UrlHandlerLauncherActivity) and its aliases are declared android:enabled="false" and no HushGram patch
  touches them, so whether Instagram switches them on at run time, and so whether step 4 shows Instagram, is
  not known. instagr.am and m.instagram.com go through such an alias.
- Bugs found by reading the new opt-in code (all off by default, none reproduced, none fixed, to keep our
  difference from upstream small): "Reel buttons in a row" keeps the pages (and their screen) in memory for as
  long as the switch is on, and "Whole story in the story menu" may do the same (suspected);
  "Hide reels you've seen" keeps its list of 3000 reel numbers in private storage after you switch it off;
  "Select all in Your activity" adds a listener on every screen and searches the view tree every 400 ms even
  with the switch off (always on, a small battery cost), and with the switch on it taps up to 20,000 tiles by
  accessibility clicks; the Reels filters ask Instagram for its next page when they empty a page (at most 8 in
  a row per 30 seconds), which Instagram could notice; "Follow dates in your lists" can hold a lock while the
  main thread waits for it, and "Favorite comment GIFs" reads files on the main thread (both can make the screen
  stutter); the Reels window buttons register a receiver without the not-exported flag below Android 13;
  "Match the video's frame rate" watches every window on Android 15 and newer even with its switch off; a
  resumed download whose server does not state the total size skips the size check; "Skip the follow review"
  and the hidden-chats scroller click or page by themselves.
- Facebook sign-in: 0.0.22 changed it (it goes through the browser, upstream issue 760); not confirmed by the
  reporter, not tested by Lynx. Sign-in problems 240 (a right password is refused) and 440 are still open.
- Upstream reports: 831 ("Record calls" closes the app) was closed without a fix, 0.0.23 turns Record calls off
  after a crash; 911 (battery heat on a clone) is open. Reports 827 and 829 are fixed in 0.0.23 and 921 and 934
  are claimed fixed (not checked by Lynx). Older ones listed for 0.0.22 and not rechecked for 0.0.23: 805
  (black bar on reels with Clear mode and 3-button navigation), 791 (reels stuck on the first frame after
  returning to the Reels tab), 777 (reels keep the screen awake), 813 (a one-time photo vanishes), 749 (chat
  jitter with "Glass in chats" on).
- "Hide reels by caption words" (off by default) saves two settings to the phone's storage each time a new item
  is hidden, so the screen can stutter when many items match (suspected from the code, not reproduced).
- The pack makes the re-signed Instagram accept its own signing key in place of Meta's ("Restore trust on
  re-signed builds", always on). It is only as private as the key Morphe Manager signs with: do not share it.
- Meta can detect patched builds and has restricted accounts (upstream issues 317, 405, 615, closed without a
  root cause). All "ghost" style switches (anonymous story views, hidden typing) start off. Try a spare account.
- Chat history tools (off by default) can freeze the screen on a very long chat (suspected, not proven). Chat
  export (off by default) writes the chat as plain text into the shared Download folder; "Select messages" in it
  can also copy or share chosen messages. Copy text (off by default) sends a screenshot of a reel or story to
  Google Lens. "Translate caption", Lens and "Open with" hand text or a file to another app when you tap them.
  All were left in as upstream wrote them.
- Unit test HushgramPauseTest `anExceptionSwallowedOffTheMainThreadPutsTheReportBack[30]` and `[37]` fail on
  this Windows PC on JDK 21 and on JDK 25 alike (checked 2026-11-28 and again on 0.0.23 with JDK 25), so they
  are not a JDK 21 issue. The patches' own tests pass; the fixture tests (975) are skipped here because only one
  of the four Instagram 457 builds they read is on this PC.

## How to build

In Git Bash from this folder (needs JDK 21, the Android SDK and a GitHub token with read:packages):

    export JAVA_HOME="C:/Users/thoma/.jdks/temurin-21.0.13" ANDROID_HOME="C:/Users/thoma/Android/Sdk"
    export GITHUB_ACTOR=xhyxfxxc GITHUB_TOKEN="$(gh auth token)"
    cd packs/instagram
    ./gradlew :patches:generatePatchesList :patches:buildAndroid -Pversion=0.0.23-lynx.1 --no-daemon

The bundle is written to patches/build/release/patches-<version>.mpp and is unsigned. The build rewrites the
version line of patches-list.json: do not commit that change. The build stops on files git does not know yet,
so add any new file under packs/instagram to git first. Tests, if wanted: the extension's on JDK 25, as
upstream asks (JAVA_HOME=C:/Users/thoma/.jdks/temurin-25.0.5.1):
./gradlew :extensions:instagram:testDebugUnitTest --no-daemon (about 33 minutes), and the patches' on JDK 21:
./gradlew :patches:test --no-daemon (about 9 minutes). The bundle itself is always built with JDK 21.

## How to add it to Morphe Manager

On the phone: Sources, plus, paste

    https://raw.githubusercontent.com/xhyxfxxc/lynx-patches/main/packs/instagram/patches-bundle.json
