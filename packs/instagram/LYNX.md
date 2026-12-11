# HushGram (Lynx build)

## Status

Lynx version 0.0.24-lynx.1 was prepared on 2026-12-09 by the scheduled upstream check and released on 2026-12-11,
on the owner's decision of that day: "automatically adapt to the latest versions going forward and publish them
whenever you can; but note if there are any cons." It replaces the published 0.0.23-lynx.1 (the version Morphe
Manager gets from the Lynx source). The scheduled run had parked it only because upstream changed build files
beyond version numbers (a Gradle lint cache input in the root build file, the unit-test memory 2g -> 3g, and the
lint file-size cap 8192 -> 16384 KB). All three were read and accepted: no new plugin, repository or download, and
none of them ends up in the bundle.
Requirements: Morphe Manager 2.10.2 or newer (Morphe Desktop 2.6.3 or newer), because the bundle is built for
morphe-patcher 2.8.2; the same Instagram, 457.0.0.55.73, build 386314341.

## What this is

A set of patches for the Instagram app (com.instagram.android), for use with Morphe. It is HushGram 0.0.24
by SysAdminDoc (https://github.com/SysAdminDoc/HushGram, commit 3f6c9e5), with small changes by Lynx (listed
below). It was written for Instagram 457.0.0.55.73 (arm64-v8a, build 386314341) and only that version. Lynx
version: 0.0.24-lynx.1 (released on 2026-12-11; it replaces 0.0.23-lynx.1).

Terms: a "patch" runs on your PC when you patch the app and rewrites it. The "extension" is the Java code
added to Instagram that runs inside it. A "bundle" (.mpp) is the built pack that Morphe applies. A "switch" is
an on/off setting in HushGram's own settings screen inside Instagram.

## What you need

- Instagram 457.0.0.55.73, build 386314341, from APKMirror: the bundle labelled arm64-v8a, 480-640dpi,
  Android 9.0+. The patches refuse any other Instagram version. Uninstall the Play Store Instagram first (the
  patched app is signed with another key, so it cannot go over it, and uninstalling signs you out).
- Morphe Manager 2.10.2 or newer on the phone. This pack is built for a newer patching engine (morphe-patcher
  2.8.2) than 0.0.23 was (2.6.0), so a Manager older than 2.10.2 will not take it (upstream says an older Manager
  asks for an update instead of patching).
- Morphe Desktop 2.6.3 or newer if you patch on a PC. An older Desktop refuses this bundle.

## What is new for you in 0.0.24

Upstream released 0.0.24 on 2026-12-06. Its changelog lists 28 new features, 34 bug fixes and 13 improvements,
and the tagged source holds more: upstream files 31 further features, 33 fixes and 5 improvements under
"Unreleased" in the same changelog, and they are in this build. The pack now has 216 patches (4 new), 211 of
them in the default selection. Nothing was removed or renamed, and no default was changed. Nearly every new
feature is a switch that starts off, so a freshly patched Instagram looks the same until you turn something on.
The main additions:
- Four new patches, each with its switch off: Map button on Search, Save chat photos and videos (hold a photo
  or video in a chat and tap Save), Swipe through saved reels, iOS look for shared posts.
- Reels: a play and pause button, slide to change the 2x hold speed, view counts, floating buttons on a long
  press, no menu on a long press, keep the tab bar on Search reels, keep the reel above other sheets.
- Chats: your own picture, GIF or short video behind a chat, a chat menu with the buttons you pick, a shortcut
  chat you can open with a tab long press.
- Feed, Stories and downloads: endless carousels, hide hashtags in captions, a menu order you choose, hide
  stories from business accounts, 2x on video stories, a green dot on reels you already saved, file name
  tokens for the caption, a separate folder for comment media.
- Look: all glass and blur switches now sit in one Liquid glass section (more glass options, all off), the
  HushGram settings have a new look with category cards, and Settings language lets HushGram's own screens use
  another language than Instagram.
- Bug fixes include the empty band at the top of Home, the glass tab bar on Instagram's newer tab bar, a
  reel's sound carrying on under a photo, and Meta AI buttons on the share sheet.

## Why it is here

Someone else wrote this pack. Lynx keeps a reviewed copy of the source here and builds the bundle from it
with Lynx CI, not from the author's own download. This is not the original and its author has not endorsed
it. The licence is GPL-3.0 (see LICENSE and NOTICE).

## What Lynx changed

The same six changes as in 0.0.22 and 0.0.23. Each was checked in the files after the merge of 0.0.24
(file:line):
1. Report a problem and the About "Source code and issues" row now go to Lynx, not to the original author.
   Report a problem opens a new issue on https://github.com/xhyxfxxc/lynx-patches/issues/new with the versions,
   the phone and the switches that are on filled into the Lynx bug form. The source row opens
   https://github.com/xhyxfxxc/lynx-patches/tree/main/packs/instagram. The Ko-fi support link is untouched.
   Files: settings/ReportProblemForm.java:35 (repository), :38 (issues address), :45 (form);
   settings/HushgramPreferenceFragment.java:236 (source address); tests ReportProblemFormTest.java:32,
   SupportRowSettingsTest.java:135, :189 and :213.
2. The seek bar preview strip (the small pictures when you drag a reel's bar) now uses the same address check
   as the other save paths, so it is not refused behind a VPN or proxy. Still only Meta's media servers, only
   HTTPS. File: download/SeekSprites.java:62 (one line).
3. The pack says it is a modified version, as the licence asks: the bundle is named "HushGram (Lynx build)",
   its source, website and contact point at Lynx, the author reads "SysAdminDoc, modified by xhyxfxxc", and
   NOTICE starts with a Lynx section above the unchanged original text (it now names HushGram 0.0.24). Files:
   patches/build.gradle.kts:695 (name), :697 (source), :698 (author), :699 (contact), :700 (website);
   NOTICE lines 1 to 9.
4. Build only: the extension tests wanted .github/ISSUE_TEMPLATE/bug_report.yml inside this folder, which the
   import leaves out. The test input now points at the Lynx repository's own form two folders up (and does not
   fail when it is missing). Nothing in the bundle changes. File: extensions/instagram/build.gradle.kts:1500.
5. This file (LYNX.md). Our test ReportProblemFormTest (from line 32) checks the field names against the Lynx
   form, and L10nCatalogTest.java:54 carries the Lynx source address.
6. Build only: the dependency checksum list also accepts the Linux build of the Android resource tool aapt2
   (Google's own checksum), because upstream builds only on Windows. File: gradle/verification-metadata.xml,
   lines 364 to 366.
0.0.24 needed no new Lynx change, and no upstream default was changed. Only the version moved (packs.json:
0.0.24-lynx.1, and the NOTICE line).

## New in 0.0.24: what the review found

Nothing critical and nothing high. No new web address the pack talks to, no new permission, no new component
other apps can reach, no change to the launcher icons (nine, all disabled until you pick one). Worth knowing:
1. Four new patches (Map button on Search, Save chat photos and videos, Swipe through saved reels, iOS look for
   shared posts). They are in the default selection but their feature switches are off, so they do nothing
   until you turn them on. About 70 new settings in all, every one off or neutral; no existing default changed.
2. The notice at the top of HushGram's settings changed. The sign-in notice is gone; a risk notice, "Your
   account could get banned", takes its place (Instagram can suspend accounts on changed versions of its app;
   "Got it" hides it for good). Switches that change what Instagram sends to Meta now carry a red "!".
3. "Restore trust on re-signed builds" (always on, as before) now also tells Instagram that the Play Store is not
   installed, so Play's "Download features" dialog stops appearing every day on a re-signed Instagram. The
   change is local: it answers a question inside the app, nothing is sent anywhere.
4. "Stop background helpers" is new and off by default. With it on, HushGram switches off two of Instagram's own
   background parts (the keep-warm receiver and the task-life service) through Android's package manager.
   Android keeps that change across restarts and updates, so it persists until you switch it off in HushGram,
   which puts them back. Push messages are not touched.
5. "Lock messages" (off by default) now opens as soon as your face is recognized, with no Confirm tap. That is
   convenient and a little weaker: a face match alone unlocks it.
6. The settings export file now also contains the account list you type under "Only these profiles" (Profile
   history). Do not share an export if those names are private.
7. Nothing new is sent off the phone. The review searched all 32,381 added extension lines for network, socket,
   web view, code loading, cookie, Base64 and cipher calls and found none. The only hits were: creating files
   in the download folder you picked (an existing feature), reading the picture or GIF you choose in the system
   picker for "Chat background", and the help.instagram.com address, which opens only when you tap it.
Still true from 0.0.23 and 0.0.22: "GmsCore support" is off by default (leave it unselected unless you run
microG-RE); "Ask for VP9 instead of AV1" is off by default (leave it off); "Record calls" is off by default
(with it on, a Record button saves the voices of a call as an audio file; recording a call can need everyone's
consent, and in New South Wales it generally does); "Hide notifications by type" keeps one sample line (up to 120
characters) for each of up to 80 kinds of notification in the app's private storage, never exported or uploaded
(on by default, local only).

## What was reviewed and what was not

The update was reviewed by reading the source (no run) on 2026-12-09 by four reviewers (the extension, the
shared library, the patches, and tests, scripts, docs and upstream issues) plus the lead's own re-check of the
build files, the network and storage code and the new files they flagged (PlayFeatureDownloads, the background
helpers receiver, the message lock). Verdict: safe to build; not clean for an unattended publish only because of
the build-file changes in Status above. The review file is local (upstream-src/_audit/hushgram-v0.0.24-review.md,
not in git). Not reviewed line by line: the 825 files of the merge are mostly new translations (matched to the
tables) and small changed patch files (searched for risky calls only), and the bodies of the tests.
A reviewer flagged as MEDIUM, suspected, that several default-on patches (Restore trust, Background play, Expand
captions, Stop wake-ups and others) have new hard-fail anchors, so a different Instagram build could make them
fail; all about 75 literal anchors exist in build 386314341 and the validate run below proves it.

## What was tested

Everything below was done on 2026-12-09 by the scheduled check (nobody at the PC, no phone, no signed-in
account). The evidence files are in C:/Users/thoma/Morpheapp/out/instagram/lynx-0.0.24/ (local, not in git).
- Build: ./gradlew :patches:generatePatchesList :patches:buildAndroid -Pversion=0.0.24-lynx.1 --no-daemon with
  JDK 21: BUILD SUCCESSFUL in 3 min 51 s with dependency verification on, and the bundle check passed (216
  patches, all three code parts non-empty). Bundle patches-0.0.24-lynx.1.mpp, 14,248,929 bytes, SHA-256
  0ef14e21cf5d81957c4e1edfb18bb3ed13fc50b9e54f7327bcc2d22c8462a1a8. The build only rewrote the version line of
  patches-list.json, which was put back. The checksums upstream added to gradle/verification-metadata.xml: the
  two morphe-patcher ones (2.7.0 and 2.8.2) carry upstream's note that they equal the SHA-256 GitHub Packages
  publishes (not rechecked by Lynx: no downloads in an unattended run); the JitPack ones (ARSCLib, smali) have no
  publisher checksum, and the 2.8.2 patcher, smali and ARSCLib values are identical to those the Facebook pack's
  build checked on the same night.
- Validate (Morphe Desktop 2.6.3, original Instagram 457.0.0.55.73 build 386314341): 211 patches applied, 0
  failed. Against the 0.0.23-lynx.1 build exactly four were added and none lost: Map button on Search; Save chat
  photos and videos; Swipe through saved reels; iOS look for shared posts. With "GmsCore support" switched on as
  well: 212 applied, 0 failed. The same two notes as for 0.0.23 (the Clean up Reels clear-mode note, and "Find
  the reel you came from" finding no "is_active_trial" getter on Media in this build, so it does not look for trial
  reels but still applies) and nothing new. This proves the patches fit this build, not that every feature works.
- Web names in the bundle (against 0.0.23-lynx.1): one added, help.instagram.com, which is the help page that the
  new "If your account gets suspended" row opens when you tap it (HushgramPreferenceFragment.java:266 and :5126);
  one gone, h.ru (a false positive of the checking tool, seen in 0.0.23).
- Static checks on the patched app: against the original 457, only the three advertising ID permissions are
  gone and none was added; the only new exported components are the nine disabled launcher icons (the same nine
  as in 0.0.23) and the BackgroundPlayService, which is not exported. Against the patched 0.0.23 app there is no
  difference at all: same 83 permission entries, same 765 components, same 123 exported ones. With "GmsCore
  support" on, the only change is the push permission com.google.android.c2dm.permission.RECEIVE swapped for
  app.revanced.android.c2dm.permission.RECEIVE (as in 0.0.23).
- Unit tests: extension tests on JDK 25 (34 minutes): 836 classes, 16,045 tests, 2 failed (the two known ones,
  see below), 5 skipped (the same five as in 0.0.23: ffmpeg or ffprobe is not installed here for MkvJoinTest,
  Mp4JoinTest twice and VideoMetadataTest.ffprobeReadsThePostTime[30]; DataUseTest.linksAreNotFollowed, because
  this PC cannot make symbolic links). Patches tests on JDK 21 (9 minutes): 468 classes, 3,955 tests, 0 failed,
  1,053 skipped (all of them fixture tests: they need four builds of Instagram 457.0.0.55.73 in
  HUSHGRAM_FIXTURE_DIR and only the arm64 386314341 build is on this PC). Test review: no Lynx test was added,
  changed or removed, because there was no Lynx code change. Upstream's 88 new test files do not cover what Lynx
  tests (the Lynx addresses and the Lynx bug form), so none of ReportProblemFormTest, SupportRowSettingsTest
  and L10nCatalogTest became redundant, and all three pass. Upstream itself deleted SignInNoticeTest (its sign-in
  notice became the risk notice, now RiskNoticeTest).
- Emulator start-up test (tools/emu_smoke.py, Android emulator, no account on it): PASS. The original Instagram
  457.0.0.55.73 (build 386314341) and the patched 0.0.24-lynx.1 bundle both installed, ran and showed the same
  signed-out first screen, with 0 fatal errors, 0 "not responding" reports and 0 class-loading errors; the
  patched app logged 6 patch lines, so the patch code loaded.
- Not tested: nobody was signed in, so feeds, HushGram's settings screen and the new features were not tried
  on a device. The adb help for Instagram links (Known problems) was only checked to have survived the merge;
  the manifest's verified link filters were not compared again, because the target build is unchanged.

## Upstream documentation that does not apply to this build

The upstream README, CONTRIBUTING and docs describe the original author's own releases. For this build: add
the Lynx source (below) and report problems at https://github.com/xhyxfxxc/lynx-patches/issues. Ignore
README.md line 27 (v0.0.23 and 212 patches, upstream links; upstream has not updated it, the badge on line 4
says 0.0.24), lines 36 and 42 (upstream add-source and release downloads), line 374 (upstream bug forms and
Discussions), "Verify a download" from line 400 (checksums of upstream's release; the Lynx bundle is unsigned)
and CONTRIBUTING.md (upstream tracker and release steps).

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
- New in 0.0.24, reported upstream, not fixed in this build: topic search (a hashtag or a topic typed in Search)
  shows only Accounts while "Hide Meta AI in search" is on, and it is on by default (upstream issue 1068; upstream
  fixed it after the 0.0.24 tag, in commit 27ddd47, and Lynx did not port it so as not to add a code change of
  its own). Workaround: switch "Hide Meta AI in search" off in HushGram settings. Not reproduced by Lynx. If you
  would rather not live with it, wait for upstream 0.0.25.
- New in 0.0.24: memory keeps growing when "Glass tab bar" or "Reel buttons in a row" is on (upstream issue
  1065, fixed in upstream's main after the tag, in 002b726 and 82ffe45). Both switches are off by default; keep
  them off. The glass tab bar also has drawing bugs open upstream (issues 1057, 1100, 1083 and 1062); the
  glass switches are all off by default.
- Found by the review, not fixed, none proven: ViewerChat looks up a local value with .single() outside its
  error guard, so seven features that depend on it could stop together if Instagram changes that code (low);
  "Save chat photos and videos" offers no Save for a photo or video that "Keep in chat"
  kept (by design: a one-time photo is never saved), and a reviewer suspects it can also miss a normal one (low).
- Facebook sign-in: 0.0.22 changed it (it goes through the browser, upstream issue 760); not confirmed by the
  reporter, not tested by Lynx. Sign-in problems 240 (a right password is refused) and 440 are still open.
- Upstream reports: 831 ("Record calls" closes the app) was closed without a fix, 0.0.23 turns Record calls off
  after a crash; 911 (battery heat on a clone) is open. Reports 827 and 829 are fixed in 0.0.23 and 921 and 934
  are claimed fixed (not checked by Lynx). Older ones listed for 0.0.22 and not rechecked for 0.0.23 or 0.0.24: 805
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
  this Windows PC on JDK 21 and on JDK 25 alike (checked 2026-11-28, and again on 0.0.23 and on 0.0.24 with JDK 25), so they
  are not a JDK 21 issue. The patches' own tests pass; the fixture tests (1,053) are skipped here because only one
  of the four Instagram 457 builds they read is on this PC.

## How to build

In Git Bash from this folder (needs JDK 21, the Android SDK and a GitHub token with read:packages):

    export JAVA_HOME="C:/Users/thoma/.jdks/temurin-21.0.13" ANDROID_HOME="C:/Users/thoma/Android/Sdk"
    export GITHUB_ACTOR=xhyxfxxc GITHUB_TOKEN="$(gh auth token)"
    cd packs/instagram
    ./gradlew :patches:generatePatchesList :patches:buildAndroid -Pversion=0.0.24-lynx.1 --no-daemon

The bundle is written to patches/build/release/patches-<version>.mpp and is unsigned. The build rewrites the
version line of patches-list.json: do not commit that change. The build stops on files git does not know yet,
so add any new file under packs/instagram to git first. Tests, if wanted: the extension's on JDK 25, as
upstream asks (JAVA_HOME=C:/Users/thoma/.jdks/temurin-25.0.5.1):
./gradlew :extensions:instagram:testDebugUnitTest --no-daemon (about 34 minutes), and the patches' on JDK 21:
./gradlew :patches:test --no-daemon (about 9 minutes). The bundle itself is always built with JDK 21.

## How to add it to Morphe Manager

On the phone: Sources, plus, paste

    https://raw.githubusercontent.com/xhyxfxxc/lynx-patches/main/packs/instagram/patches-bundle.json
