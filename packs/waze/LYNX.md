# bearinmind Waze patches (Lynx build)

State: PREPARED, NOT PUBLISHED. 2.10.3-lynx.1 is built and checked but waits for the owner's decision on the patch
"Any media app" (see "What is new in 2.10.3"). The version people can add today is still 2.10.0-lynx.1.

## What this is

A set of patches for the Waze app (com.waze, versions 5.24.5.0 to 5.27.5.0), for use with Morphe. It is the Waze
part of "bearinmind patches" 2.10.3 by bearinmindcat (https://github.com/bearinmindcat/morphe-patches, commit
97dee34), with a few changes by Lynx. The upstream project patches 87 apps; only its Waze files are in this
folder. Lynx version: 2.10.3-lynx.1.

Terms: a "patch" runs on your PC when you patch the app and rewrites it. The "extension" is the Java code that is
added to Waze and runs inside it. A "bundle" (.mpp) is the built pack that Morphe applies.

## Why it is here

Someone else wrote this pack. Lynx keeps a reviewed copy of the source in this folder and builds it with Lynx CI,
so the bundle comes from source that was read, not from the author's own download. This is not the original and
its author has not endorsed it. The licence is GPL-3.0 (see LICENSE and NOTICE).

## What Lynx changed

1. The bundle description names only the Waze patches (patches/build.gradle.kts). The upstream text listed all 87
   apps. Nothing else was needed to build this Waze-only copy.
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
5. This file (LYNX.md). README.md and CHANGELOG.md are upstream's own and were not edited: they describe all of its
   apps and still list the removed patch.

Nothing else was changed in 2.10.3. In particular the new patch "Any media app" is exactly as upstream ships it,
including that it is on by default.

## What is new in 2.10.3

Everything below is upstream's work (releases 2.10.1, 2.10.2 and 2.10.3), for Waze only.

- "Any media app" (new patch, ON by default, as upstream ships it). Waze's own audio player normally lists only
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
  Leave "Any media app" unticked when you patch and none of this is added. The owner decides later whether it
  stays on by default in the Lynx build.
- Spotify through its media session (upstream issue 213): Waze's audio player shows and controls Spotify by
  following Spotify's media session. Spotify only lets the genuine Waze use its own route, so a re-signed Waze
  takes this one. It is part of "Any media app".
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

- MEDIUM: "Any media app" is on by default and widens the list of music apps Waze trusts, with no signature check.
  Waze's list of audio partners is the gate for one of its exported services, so an installed app of that shape can
  pose as a music partner of Waze (audio part only). It is the same kind of hole as the old finding F4, for more
  apps.
- MEDIUM: the same patch adds the manifest items and the notification access prompt described above. Upstream's
  README does not mention the prompt.
- LOW: the extension writes the playing track's title and the names of media apps to the phone's log at INFO
  level; the debug self-tests grew (they only work after an adb command on the phone); the token used when a
  music app is picked is predictable; the old F4 prefix match is unchanged.
- Suspected performance or reliability problems, not confirmed and not blocking: a scan of installed packages on
  Waze's main thread on every package change (MusicApps.java), a flag in SpotifySession that is set before the
  listener is registered, and a helper that calls every no-argument String method of Waze's session manager by
  reflection. They do not block the upgrade because none was seen to fail and all the reflection fails soft: at
  worst a music source does not show up.
- Upstream reports no crash or failed patch on 2.10.1 to 2.10.3, which is weak evidence (2.5 days old).

Tests run on the PC on 2026-11-30 with the bundle built from this folder (`--rerun-tasks --no-build-cache`,
JDK 21, local build sha256 327c8014d9f871e771e8b8796ceac333eba2bfaae51b673a752133dfdef568a6):

- Applying to the original Waze 5.27.5.0 with Morphe Desktop 2.3.0 (`patch --validate`, never forced): the default
  set applies 15 patches, none failed. They are the 14 of 2.10.0-lynx.1 plus "Any media app". With every patch
  that is off by default switched on as well, all 27 apply. Morphe Desktop 2.2.0 (the version used for 2.10.0)
  gave the same default result. The patcher the pack is built on is Morphe patcher 2.0.0, unchanged from 2.10.0.
- The bundle contains no web address that the 2.10.0-lynx.1 bundle did not (0 hosts added, 0 removed), and the
  Java source has the same 5 URL strings as before.
- The patched app's manifest differs from the 2.10.0-lynx.1 patched app's by exactly three lines: the "queries"
  entry for the media browser service, the exported service MediaAccess and the service SpotifySession (not
  exported). No permission was added or removed. Against the original Waze, the only other differences are the
  six permissions "Remove permissions" takes away (as before). Switching on every off-by-default patch changes
  nothing in the manifest.
- Unit tests: the pack has none (the test tasks have no sources), so there was nothing to run, remove or add.
  No Lynx test was added: the Lynx changes (the removed patch, the camera server list and size limit) have no
  test set-up in this pack to build on, and a new test framework was not created.
- The emulator start-up test (`tools/emu_smoke.py`, Android 15 emulator, no account) said PASS on 2026-11-30 for
  Waze 5.27.5.0 patched with the 15 default patches of 2.10.3-lynx.1: the original and the patched app both
  install, keep running and show the same first-run "location permission" screen
  (com.waze.location.LocationPermissionActivity), with no fatal error, no "not responding" report and no
  class-loading error. The pack logs nothing at start-up, so the test cannot show that the patch code ran. It
  proves start-up only.

Not tested: signed-in use of Waze, navigation, a real phone (the only install was on the emulator), Android Auto,
the audio player with "Any media app", Spotify or any other music app with the new patch, the notification-access
prompt, and the other four Waze versions the pack names (5.27.0.1, 5.26.90.901, 5.26.5.0 and 5.24.5.0): only
5.27.5.0 was patched.

## Known problems that are not fixed

- "Remove permissions" is on by default and takes away the calendar, contacts, phone state and camera permissions
  (also profile and advertising ID). Waze's calendar and contacts features stop working by design (upstream
  issue 191).
- A re-signed Waze does not appear in Android Auto unless "Unknown sources" is enabled there (issue 88; closed
  upstream with no fix recorded, it is a limit of re-signing).
- Spotify inside Waze may show "Nothing is playing" (issue 213). Upstream says 2.10.3 fixes it through Spotify's
  media session (see "Any media app"). Nobody has confirmed that with this build.
- Waze 5.28 is not supported (upstream issue 259). The pack names Waze 5.24.5.0 to 5.27.5.0; a newer Waze was not
  tried here.
- The camera layers, once switched on, send the rough map area the car is in (a square about 25 km wide) and
  your IP address to public Overpass servers (overpass-api.de, lz4.overpass-api.de, z.overpass-api.de and
  overpass.private.coffee). They are off until you switch them on.
- "Patched YouTube Music" accepts any app whose receiver class name starts with a known music app's package name,
  so a hostile app could pose as a music partner of Waze (audit finding F4). "Any media app" widens this to every
  app that is an Android Auto media app (see above).
- Debug self-test receivers exist but only work after an adb command on the phone (audit finding F5). There are
  more of them in 2.10.3.
- Low findings of the 2.10.3 review, not fixed: the playing track's title and the media apps' names are written
  to the phone's log, and the token for picking a music app is predictable.

## How to build

In Git Bash from this folder (needs JDK 21, the Android SDK and a GitHub token with read:packages):

    export JAVA_HOME="C:/Users/thoma/.jdks/temurin-21.0.13" ANDROID_HOME="C:/Users/thoma/Android/Sdk"
    export GITHUB_ACTOR=xhyxfxxc GITHUB_TOKEN="$(gh auth token)"
    cd packs/waze
    ./gradlew :patches:buildAndroid -Pversion=2.10.3-lynx.1 --no-daemon

The bundle is written to patches/build/libs/patches-2.10.3-lynx.1.mpp. It is unsigned.

## How to add it to Morphe Manager

On the phone: Sources, plus, paste

    https://raw.githubusercontent.com/xhyxfxxc/lynx-patches/main/packs/waze/patches-bundle.json
