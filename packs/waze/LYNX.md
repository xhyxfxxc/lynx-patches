# bearinmind Waze patches (Lynx build)

State: this folder holds version 2.10.6-lynx.1, prepared on 2026-12-25 by the scheduled check. It is not published
yet; the published version is 2.10.5-lynx.1. Upstream 2.10.6 only added Hotels.com, Tripadvisor and Hostelworld
patches and changes for Google Maps and the Samsung keyboard, none for Waze, so for Waze nothing changes (same
patches, same code apart from the version string). The owner's decision of 2026-12-11 lets the scheduled run publish
it: "automatically adapt to the latest versions going forward and publish them whenever you can; but note if there
are any cons."

## What this is

A set of patches for the Waze app (com.waze, versions 5.24.5.0 to 5.27.5.0), for use with Morphe. It is the Waze
part of "bearinmind patches" 2.10.6 by bearinmindcat (https://github.com/bearinmindcat/morphe-patches, commit
100da31), with a few changes by Lynx. The upstream project patches 87 apps (as of 2.10.3; 2.10.4 added Yelp, 2.10.5
added Google Translate, KAYAK and momondo, 2.10.6 added Hotels.com, Tripadvisor and Hostelworld); only its Waze
files are in this folder. Lynx version: 2.10.6-lynx.1 (prepared on 2026-12-25, not published; the published one is
2.10.5-lynx.1, from upstream 2.10.5, commit fe4a6a1).

Terms: a "patch" runs on your PC when you patch the app and rewrites it. The "extension" is the Java code that is
added to Waze and runs inside it. A "bundle" (.mpp) is the built pack that Morphe applies.

## Why it is here

Someone else wrote this pack. Lynx keeps a reviewed copy of the source in this folder and builds it with Lynx CI,
so the bundle comes from source that was read, not from the author's own download. This is not the original and
its author has not endorsed it. The licence is GPL-3.0 (see LICENSE and NOTICE).

## What Lynx changed

1. The bundle description names only the Waze patches (patches/build.gradle.kts). The upstream text listed all 87
   apps. Nothing else was needed to build this Waze-only copy.
   When 2.10.4 was merged, this line conflicted once: upstream added the Yelp patches to its long description
   text. The conflict was resolved by keeping the Lynx Waze-only text, so the file is exactly as in 2.10.3-lynx.1.
   When 2.10.5 was merged, the description conflicted again (upstream added Google Translate, KAYAK and momondo to
   its long text) and was resolved the same way, keeping the Lynx Waze-only text, so the file is exactly as in
   2.10.4-lynx.1.
   When 2.10.6 was merged there was no conflict: upstream did not change this file.
2. The patch "Share alerts with Maps" is removed. It was on by default. It sent a broadcast with the position of
   the alerts around the car to every app on the phone, again every 60 seconds, let any app ask for a re-send, and
   let any app start Waze's engine in the background through Waze's open AIDLService. It only fed the author's
   Google Maps patches, which are not part of this pack. Removed: Bridge.java, the patch in
   WazeShareAlertsPatch.kt and its switch in Customization.java. The file WazeShareAlertsPatch.kt stays because
   the unrelated patch "Stay awake in the background" (off by default) lives in it; its descriptions no longer
   say "for Maps".
   When 2.10.3 was merged, this file was the one merge conflict: upstream had changed the removed patch (a new
   WAKE filter on Waze's AIDLService, upstream issue 207). The conflict was resolved by keeping the patch removed.
   That new WAKE filter belongs to the removed patch, so it is not in this build.
3. "Flock cameras" and "Speed camera alerts" (both off until you switch them on inside Waze) ask public
   OpenStreetMap (Overpass) servers for cameras. In OsmCameras.java the server maps.mail.ru (a Mail.ru mirror) is
   removed from the list, redirects are no longer followed, and a reply bigger than 8 MB is refused.
4. The pack says it is a modified version, as the licence asks: the bundle is named "bearinmind Waze patches (Lynx
   build)", its source and website point at Lynx, the author reads "bearinmindcat, modified by xhyxfxxc", and
   NOTICE starts with a Lynx section above the unchanged original text. Files: patches/build.gradle.kts, NOTICE.
5. The new patch "Any media app" (new in 2.10.3) is OFF by default in the Lynx build (owner decision 2026-11-30).
   Upstream ships it on. Why: the patch adds a notification-listener service (MediaAccess) to Waze, makes Waze ask
   you for notification access, and lets any installed app that calls itself an Android Auto music app appear as a
   music source in Waze, with no check of who made that app. How to get it: switch the patch on in Morphe when you
   patch Waze. Then Spotify inside a re-signed Waze works through it (issue 213). If you switch the patch on, its
   switch on Waze's Customization screen also starts on, as upstream has it. With the patch off (the default) the
   manifest of the patched app is the same as in 2.10.0-lynx.1: no new service, no "queries" entry, no notification
   access prompt, and Waze's list of music apps is not widened (checked in the code and on the built app, see "What
   was reviewed"). The extension's code for it is still inside the bundle (the extension is added whole), but
   nothing calls it and Android cannot start the two services without their manifest entries. The change is one
   line plus a comment in patches/src/main/kotlin/org/ungoogled/patches/waze/WazeAnyMediaAppPatch.kt:
   `default = false,`. "Patched YouTube Music" (on by default) is unchanged and shares only the partner list hook
   with it.
6. This file (LYNX.md). README.md and CHANGELOG.md are upstream's own and were not edited: they describe all of its
   apps and still list the removed patch.

Nothing else was changed in 2.10.3, and nothing was added in 2.10.4, 2.10.5 or 2.10.6. The new patch "Any media app" is
otherwise exactly as upstream ships it.

## What is new in 2.10.6

Upstream release 2.10.6 (2026-12-22) has nothing for Waze. It adds Hotels.com, Tripadvisor and Hostelworld patches
and makes changes for Google Maps and the Samsung keyboard (SBoard). This pack leaves all of those out (their files
are outside the filter in packs/packs.json). Of the files this pack keeps, only text and a version number changed:
CHANGELOG.md (the 2.10.6 entry), README.md (patch counts and tables for the other apps; upstream's own file, not
edited by Lynx) and gradle.properties (version 2.10.5 to 2.10.6). No Waze code, extension, build script, Gradle
wrapper, dependency or plugin changed, so the built bundle has the same code as 2.10.5-lynx.1.

## What is new in 2.10.5

Upstream release 2.10.5 (2026-12-18) has nothing for Waze. It adds patches for Google Translate, KAYAK and momondo
and fixes for Gmail, LG Gallery, Maps, Modes and Routines, One UI Home, OnePlus My Files and Samsung Gallery. This
pack carries none of those (their files are outside the filter in packs/packs.json). Of the files this pack keeps,
only text and a version number changed: CHANGELOG.md (the 2.10.5 entry), README.md (the patch count and three new
tables; upstream's own file, not edited by Lynx), gradle.properties (version 2.10.4 to 2.10.5) and the description
line of patches/build.gradle.kts (the conflict described in change 1). No Waze code, extension, Gradle wrapper,
dependency or plugin changed, so the built bundle has the same code as 2.10.4-lynx.1. Lynx's own section at the top
of NOTICE names the upstream version, which went from 2.10.4 to 2.10.5.

## What is new in 2.10.4

Upstream release 2.10.4 (2026-11-30, "add yelp patches") has nothing for Waze. It adds four patches for the Yelp
app, which this pack does not carry (their files are outside the filter in packs/packs.json). Of the files this
pack keeps, only text and a version number changed: CHANGELOG.md (the 2.10.4 entry), README.md (the patch count and
a Yelp table; upstream's own file, not edited by Lynx), gradle.properties (version 2.10.3 to 2.10.4) and the
description line of patches/build.gradle.kts (the conflict described in change 1). No Waze code, extension,
Gradle wrapper, dependency or plugin changed, so the built bundle has the same code as 2.10.3-lynx.1.

## What is new in 2.10.3

Everything below is upstream's work (releases 2.10.1, 2.10.2 and 2.10.3), for Waze only.

- "Any media app" (new patch; upstream ships it ON by default, the Lynx build ships it OFF, see "What Lynx
  changed", change 5). Waze's own audio player normally lists only
  the music apps that carry Waze's audio kit and that Waze's server names as partners. This patch also offers every
  Android Auto music app, and Spotify. To make that work it adds three things to Waze's manifest (the file that
  tells Android what an app contains and may do): a "queries" entry (so Waze may see apps that have a media browser
  service), a service MediaAccess (exported, but only the system can bind to it: it needs the system-only
  permission BIND_NOTIFICATION_LISTENER_SERVICE, and it is a notification listener) and a service SpotifySession
  (not exported). Waze then asks you once for notification access. You can answer "Not now". The code reads no
  notifications today: the grant is used only to follow Spotify's media session (the part of Android that shows
  what Spotify is playing). A grant stays until you take it back, so a later version could use it for more.
  The wider list has a cost: any installed app that declares itself an Android Auto media app can now appear as a
  music source in Waze, and the code does not check who signed that app (no signature check, no allow-list). The
  old pack had a smaller version of this hole (see "Known problems", the Patched YouTube Music entry).
  In the Lynx build "Any media app" is unticked unless you tick it when you patch, and then none of this is added.
- Spotify through its media session (upstream issue 213): Waze's audio player shows and controls Spotify by
  following Spotify's media session. Spotify only lets the genuine Waze use its own route, so a re-signed Waze
  takes this one. It is part of "Any media app", so it is off in the Lynx build unless you switch that patch on.
- "Alert distances" has two more options: "Reduced speed ahead" (1000 m) and "Average speed zones" (600 m). Their
  defaults are Waze's own values, so nothing changes unless you change them (upstream issue 157).
- "Speed camera alerts" has a new option "Chime": Normal (the default, as before), Loud, or Loud at alarm volume
  (the alarm stream has its own volume and also plays from the phone's speaker). "Flock cameras" uses the same
  chime. It can be changed in Waze's Customization screen too (upstream issue 87).

## What was reviewed and what was not

The first review (2026-11-23, version 2.10.0) was a static security audit of the Waze part (reading the source and
the released bundle, no run, no Waze APK). It found no data theft or remote control apart from the hole removed in
change 2. It cannot prove the released bundle behaves exactly like its source. The other 86 apps were not audited.

The upgrade to 2.10.3 was reviewed on 2026-11-30 by three reviewers (the extension, the patches, the docs and
upstream issues) and every claim that mattered was re-checked in the code. Verdict: safe with changes, nothing
critical. No network access was added (the only new "connect" is Android's own media browser, which stays on the
phone), no code is loaded from outside, and nothing reads files while patching. What it found:

- MEDIUM: "Any media app" is on by default upstream and widens the list of music apps Waze trusts, with no signature
  check. Waze's list of audio partners is the gate for one of its exported services, so an installed app of that
  shape can pose as a music partner of Waze (audio part only). It is the same kind of hole as the old finding F4,
  for more apps. Lynx answer: the patch is off by default in this build (change 5).
- MEDIUM: the same patch adds the manifest items and the notification access prompt described above. Upstream's
  README does not mention the prompt. Lynx answer: the same, off by default.
- LOW: the extension writes the playing track's title and the names of media apps to the phone's log at INFO
  level; the debug self-tests grew (they only work after an adb command on the phone); the token used when a
  music app is picked is predictable; the old F4 prefix match is unchanged.
- Suspected performance or reliability problems, not confirmed and not blocking: a scan of installed packages on
  Waze's main thread on every package change (MusicApps.java), a flag in SpotifySession that is set before the
  listener is registered, and a helper that calls every no-argument String method of Waze's session manager by
  reflection. They do not block the upgrade because none was seen to fail and all the reflection fails soft: at
  worst a music source does not show up.
- Upstream reports no crash or failed patch on 2.10.1 to 2.10.3, which is weak evidence (2.5 days old).

The upgrade to 2.10.4 was reviewed on 2026-12-03 by the main session of the scheduled check, which read the whole
upstream change (19 files; the 4 files this pack keeps changed by about 25 lines, all text or version). Verdict: no
risk for Waze. There is no Waze code, extension, Gradle wrapper, dependency or plugin change, and no network,
permission or component change is possible from this diff. The text of the diff addresses no AI or reviewer. The Yelp
patches are outside this pack and were not reviewed. Because the merge conflicted on one line (change 1), the update
was prepared and parked for the owner instead of published by the scheduled run. It was released on 2026-12-11 (see
the state line at the top).

The upgrade to 2.10.5 was reviewed on 2026-12-21 by the main session of the scheduled check, which read the whole
upstream change of the files this pack keeps (126 lines: the 2.10.5 changelog entry, the README tables, the version
number and two sentences in the bundle description). Verdict: no risk for Waze. No Waze code, extension, Gradle
wrapper, dependency, repository or plugin changed, and no network, permission or component change is possible from
this diff. The text of the diff addresses no AI or reviewer. The Google Translate, KAYAK and momondo patches and the
other fixes are outside this pack and were not reviewed. The one merge conflict (the description line, change 1) was
resolved by keeping the Lynx text, as the owner's decision of 2026-12-11 allows, so the scheduled run may publish the
update itself. The review is saved locally as C:\Users\thoma\Morpheapp\upstream-src\_audit\waze-v2.10.5-review.md
(not in git).

The upgrade to 2.10.6 was reviewed on 2026-12-25 by the main session of the scheduled check, which read the whole
upstream change of the files this pack keeps (72 lines: the 2.10.6 changelog entry, the README tables and the version
number). Verdict: nothing for Waze. No Waze code, extension, build script, Gradle wrapper, dependency, repository or
plugin changed. The text of the diff addresses no AI or reviewer. The upstream issues about Waze since the last
review are feature requests (304, 305 and 322); none reports a bug against 2.10.6. The other apps' patches are
outside this pack and were not reviewed. The review is saved locally as
C:\Users\thoma\Morpheapp\upstream-src\_audit\waze-v2.10.6-review.md (not in git).

Tests run on the PC on 2026-12-25 for 2.10.6-lynx.1 (build with `-Pversion=2.10.6-lynx.1 --rerun-tasks
--no-build-cache`, JDK 21; the build changed no tracked file; local bundle sha256
6bd482a8ba0713b7524e1f605c7c89097510ac8c06fe5396124c088ea179c1b8, 266571 bytes). Everything is compared with the
published 2.10.5-lynx.1 bundle:

- Applying to the original Waze 5.27.5.0 with Morphe Desktop 2.7.0 (`patch --validate`, never forced, default set):
  success, 14 applied, 0 failed. The 14 are exactly those of 2.10.5-lynx.1 (checked by comparing the two result
  files), and 13 patches are skipped as off by default, "Any media app" among them. The log has no SEVERE line and
  no exception. It has the same ERROR line about Waze's app target declaring no minSdk as for 2.10.5; patching
  succeeded.
- Code: `tools/zipcmp.py` says CODE IDENTICAL. 51 of 52 entries are byte for byte equal; the one that differs is
  META-INF/MANIFEST.MF. classes.dex and extensions/waze.mpe are identical.
- Web addresses: `tools/bundle_hosts.py` finds 0 hosts added and 0 removed.
- The patched app's manifest: the summary (140 lines) and the raw aapt2 dump are identical to those of
  2.10.5-lynx.1. As before, no MediaAccess, no SpotifySession and no media browser "queries" entry.
- Unit tests: `:patches:test` and `:extensions:waze:testDebugUnitTest` both say NO-SOURCE: the pack has no tests, so
  nothing ran, nothing was removed and none was added.
- The emulator start-up test (`tools/emu_smoke.py`, emulator-5584, no account) said PASS (exit 0): the original and
  the patched app both install, keep running and show the same first-run "location permission" screen
  (com.waze.location.LocationPermissionActivity), with no fatal error, no "not responding" report and no
  class-loading error (fatal=0, anr=0, class_errors=0). The pack logs nothing at start-up, so the tool warns that no
  log line has a patch tag; it proves start-up only.
- Signed-in use of Waze was NOT tested (there is no account on the emulator), and no phone was used.
- The list of patches that are on by default and the run with every patch switched on were not repeated: the code
  is identical to 2.10.3-lynx.1, for which they were done (below).

Tests run on the PC on 2026-12-21 for 2.10.5-lynx.1 (build with `--rerun-tasks --no-build-cache`, JDK 21; the build
changed no tracked file). Two builds were made: a plain one (patches-2.10.5.mpp, sha256
9e816b5744e1847e6befc15cf0f3fa074efdb4b61ec9b95aeb7c4c91e995a77d) and one with `-Pversion=2.10.5-lynx.1`, as the
release workflow does (sha256 a3822d06839352d23ccb7b0ed25bbe9f9d8725e353e17187786dae0e62386366, 266571 bytes). The
tests below used the second one. Everything is compared with the published 2.10.4-lynx.1 bundle:

- Applying to the original Waze 5.27.5.0 with Morphe Desktop 2.7.0 (`patch --validate`, never forced, default set):
  success, 14 applied, 0 failed. The 14 are exactly those of 2.10.4-lynx.1 (same names, checked by comparing the two
  result files): Alert distances, Average speed zone bar, Bigger speedometer, Change app name, Flock cameras, Full
  black, Hide ads, Map skin, Patched YouTube Music, Remove permissions, Remove sign-in prompts, Remove telemetry,
  Speed camera alerts, Speed camera sound at any speed. 13 patches are skipped as off by default, "Any media app"
  among them. 2.7.0 is the newest Morphe Desktop jar on the PC (2.8.0 exists and was not fetched); 2.10.4 was tested
  with 2.3.0. The log has no SEVERE line and no exception. It has one ERROR line that the newer jar prints: Waze's
  app target declares no minSdk while the APK needs 29. The published 2.10.4-lynx.1 bundle prints the same line with
  the same jar, so it is not new; patching succeeded and the pack's patcher (Morphe patcher 2.0.0) is unchanged.
- Code: `tools/zipcmp.py` says CODE IDENTICAL against the published 2.10.4-lynx.1 bundle. 51 of 52 entries are byte
  for byte equal; the one that differs is META-INF/MANIFEST.MF (the version string 2.10.4-lynx.1 became
  2.10.5-lynx.1, and the build time stamp). classes.dex and extensions/waze.mpe are identical. The plain build is
  CODE IDENTICAL too.
- Web addresses: `tools/bundle_hosts.py` finds 0 hosts added and 0 removed against the published bundle.
- The patched app's manifest (aapt2 dump of AndroidManifest.xml, summarised as for 2.10.4): the summary has no
  difference to that of 2.10.4-lynx.1 (same 140 lines: permissions, components and "queries"); even the raw aapt2
  dump is identical. As before, no MediaAccess, no SpotifySession and no media browser "queries" entry.
- Unit tests: Gradle lists `:patches:test` and `:extensions:waze:testDebugUnitTest`, but both say NO-SOURCE when run:
  the pack has no tests, so nothing ran, nothing was removed and none was added.
- The emulator start-up test (`tools/emu_smoke.py`, emulator-5584, no account) said PASS: the original and the
  patched app both install, keep running and show the same first-run "location permission" screen
  (com.waze.location.LocationPermissionActivity), with no fatal error, no "not responding" report and no
  class-loading error (fatal=0, anr=0, class_errors=0). The pack logs nothing at start-up, so the tool warns that no
  log line has a patch tag; it proves start-up only.
- Signed-in use of Waze was NOT tested (there is no account on the emulator), and no phone was used.
- The list of patches that are on by default and the run with every patch switched on were not repeated: the code
  is identical to 2.10.4-lynx.1 and to 2.10.3-lynx.1, for which they were done (below).

Tests run on the PC on 2026-12-03 for 2.10.4-lynx.1 (build with `--rerun-tasks --no-build-cache`, JDK 21, local
build sha256 65f96ab0b320470da520f07082ce0ebe1ab3de749710be63f1f6796056922027, 266571 bytes; the build changed no
tracked file). Everything is compared with the published 2.10.3-lynx.1 bundle:

- Applying to the original Waze 5.27.5.0 with Morphe Desktop 2.3.0, the same jar as for 2.10.3 (`patch --validate`,
  never forced, default set): 14 applied, 0 failed. The 14 are exactly those of 2.10.3-lynx.1 (same names, checked by
  comparing the two logs); 13 patches are skipped as off by default, "Any media app" among them. A newer Morphe
  Desktop (2.6.0) exists and was not used, so that the result can be compared with 2.10.3.
- Code: `tools/zipcmp.py` says CODE IDENTICAL against the published 2.10.3-lynx.1 bundle (and against the local
  2.10.3 build). 51 of 52 entries are byte for byte equal; the one that differs is META-INF/MANIFEST.MF (the version
  string 2.10.3-lynx.1 became 2.10.4-lynx.1, and the build time stamp). classes.dex and extensions/waze.mpe are
  identical.
- Web addresses: `tools/bundle_hosts.py` finds 0 hosts added and 0 removed against the published bundle.
- The patched app's manifest (aapt2 dump of AndroidManifest.xml, summarised as for 2.10.3): the summary has no
  difference to that of 2.10.3-lynx.1 (same 140 lines: permissions, components and "queries"); even the raw
  aapt2 dump is identical. As before, no MediaAccess, no SpotifySession and no media browser "queries" entry.
- Unit tests: Gradle lists `:patches:test` and `:extensions:waze:testDebugUnitTest`, but both say NO-SOURCE when run:
  the pack has no tests, so nothing ran, nothing was removed and none was added.
- The emulator start-up test (`tools/emu_smoke.py`, emulator-5584, no account) said PASS: the original and the
  patched app both install, keep running and show the same first-run "location permission" screen
  (com.waze.location.LocationPermissionActivity), with no fatal error, no "not responding" report and no
  class-loading error (fatal=0, anr=0, class_errors=0). The pack logs nothing at start-up, so the tool warns that no
  log line has a patch tag; it proves start-up only.
- The list of patches that are on by default and the run with every patch switched on were not repeated: the code
  is identical to 2.10.3-lynx.1, for which they were done (below).

Tests run on the PC on 2026-11-30 for 2.10.3-lynx.1, with the bundle built from this folder after "Any media app"
was switched off by default (`--rerun-tasks --no-build-cache`, JDK 21, local build sha256
425a574acfd69563829874049774c40e879a3642051f4ac1772115bd901b1092; an earlier build of 2.10.3-lynx.1 with the patch
on by default, sha256 327c8014d9f871e771e8b8796ceac333eba2bfaae51b673a752133dfdef568a6, was checked the same way
and is not the one that was published):

- The bundle's own patch list (`list-patches`): 27 patches, 14 on by default, and "Any media app" is not among the
  14 (it says Enabled: false).
- Applying to the original Waze 5.27.5.0 with Morphe Desktop 2.3.0 (`patch --validate`, never forced): the default
  set applies 14 patches, none failed, and they are exactly the 14 of 2.10.0-lynx.1; "Any media app" is not among
  them. With every patch that is off by default switched on as well (13 of them, "Any media app" included), all 27
  apply, none failed. Morphe Desktop 2.2.0 was not repeated for this bundle (for the earlier build, with the patch
  on by default, it gave the same result as 2.3.0). The patcher the pack is built on is Morphe patcher 2.0.0,
  unchanged from 2.10.0.
- The bundle contains no web address that the 2.10.0-lynx.1 bundle did not (0 hosts added, 0 removed), and the
  Java source has the same 5 URL strings as before.
- The default patched app's manifest (aapt2 dump of AndroidManifest.xml) is byte for byte the same as the
  2.10.0-lynx.1 patched app's: same permissions, same "queries", same components. No MediaAccess, no SpotifySession
  and no media browser "queries" entry. Against the original Waze, the only differences are the six permissions
  "Remove permissions" takes away (as before). With "Any media app" switched on (every patch on) the manifest has
  exactly three more lines than that of 2.10.0-lynx.1: the "queries" entry for the media browser service, the
  exported service MediaAccess and the service SpotifySession (not exported); no permission is added or removed.
- The code Waze runs (dexdump of the patched app, calls into the extension's MusicApps class): the default patched
  app has three, init, iconPackage and partners, which belong to "Patched YouTube Music" and the shared partner
  list. The four hooks of "Any media app" (receives, started, spotifyRoute, browser) are present only in the app
  patched with every patch on. In the code, with the patch off the switch "anyMediaApp" counts as off because the
  patch never declares it (Customization.patched() reads only what the patches declared), so the partner list is
  not widened.
- Unit tests: the pack has none (the test tasks have no sources), so there was nothing to run, remove or add.
  No Lynx test was added. A test that pins "Any media app" to off by default needs a test framework (JUnit or
  kotlin-test) on the test classpath of the :patches project; that classpath holds only kotlin-stdlib, morphe-patcher
  and smali, so it would be a new dependency (the gboard pack declares junit 4.13.2 for its tests), and this change
  adds none. The check is instead the bundle's patch list and the validate run above, both of the built bundle.
  The earlier Lynx changes (the removed patch, the camera server list and size limit) have no test either, for the
  same reason.
- The emulator start-up test (`tools/emu_smoke.py`, Android 15 emulator, no account) said PASS on 2026-11-30 for
  Waze 5.27.5.0 patched with the 14 default patches of this bundle (sha256
  425a574acfd69563829874049774c40e879a3642051f4ac1772115bd901b1092): the original and the patched app both install,
  keep running and show the same first-run "location permission" screen
  (com.waze.location.LocationPermissionActivity), with no fatal error, no "not responding" report and no
  class-loading error. The pack logs nothing at start-up, so the test cannot show that the patch code ran. It proves
  start-up only. The earlier build with "Any media app" on (15 patches) also passed the same test.

Not tested: signed-in use of Waze, navigation, a real phone (the only install was on the emulator), Android Auto,
the audio player with "Any media app" switched on (it was applied and never run), Spotify or any other music app
with the new patch, the notification-access prompt, and the other four Waze versions the pack names (5.27.0.1,
5.26.90.901, 5.26.5.0 and 5.24.5.0): only 5.27.5.0 was patched.

## Known problems that are not fixed

- "Remove permissions" is on by default and takes away the calendar, contacts, phone state and camera permissions
  (also profile and advertising ID). Waze's calendar and contacts features stop working by design (upstream
  issue 191).
- A re-signed Waze does not appear in Android Auto unless "Unknown sources" is enabled there (issue 88; closed
  upstream with no fix recorded, it is a limit of re-signing).
- Spotify inside Waze may show "Nothing is playing" (issue 213). With "Any media app" off (the Lynx default),
  Spotify inside Waze stays as in 2.10.0: Spotify only lets the genuine Waze use its own route and refuses a
  re-signed one. Upstream says 2.10.3 fixes it through Spotify's media session when "Any media app" is on (see
  change 5). Nobody has confirmed that with this build.
- Waze 5.28 is not supported (upstream issue 259). The pack names Waze 5.24.5.0 to 5.27.5.0; a newer Waze was not
  tried here.
- The camera layers, once switched on, send the rough map area the car is in (a square about 25 km wide) and
  your IP address to public Overpass servers (overpass-api.de, lz4.overpass-api.de, z.overpass-api.de and
  overpass.private.coffee). They are off until you switch them on.
- "Patched YouTube Music" accepts any app whose receiver class name starts with a known music app's package name,
  so a hostile app could pose as a music partner of Waze (audit finding F4). With "Any media app" off (the Lynx
  default) it is no wider than in 2.10.0. Switching "Any media app" on widens it to every app that is an Android
  Auto media app (see above).
- Debug self-test receivers exist but only work after an adb command on the phone (audit finding F5). There are
  more of them in 2.10.3.
- Low findings of the 2.10.3 review, not fixed: the playing track's title and the media apps' names are written
  to the phone's log, and the token for picking a music app is predictable. Both sit in the "Any media app" code,
  which is not reached while that patch is off.

## How to build

In Git Bash from this folder (needs JDK 21, the Android SDK and a GitHub token with read:packages):

    export JAVA_HOME="C:/Users/thoma/.jdks/temurin-21.0.13" ANDROID_HOME="C:/Users/thoma/Android/Sdk"
    export GITHUB_ACTOR=xhyxfxxc GITHUB_TOKEN="$(gh auth token)"
    cd packs/waze
    ./gradlew :patches:buildAndroid -Pversion=2.10.6-lynx.1 --no-daemon

The bundle is written to patches/build/libs/patches-2.10.6-lynx.1.mpp. It is unsigned. To compare a local build with
a release asset, add `--rerun-tasks --no-build-cache` (a plain build can carry stale output folders).

## How to add it to Morphe Manager

On the phone: Sources, plus, paste

    https://raw.githubusercontent.com/xhyxfxxc/lynx-patches/main/packs/waze/patches-bundle.json
