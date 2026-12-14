# HushThreads (Lynx build)

## What this is

A copy of the patch pack HushThreads 0.0.20 by SysAdminDoc (https://github.com/SysAdminDoc/HushThreads,
commit e471bcb), changed in a few places listed below. It patches the Threads app (package
`com.instagram.barcelona`, version 458.0.0.54.164) when you apply it with Morphe. Lynx version:
0.0.20-lynx.1. A "patch" is a recipe that changes the Threads app when you patch it. A "bundle" is the
built pack (a `.mpp` file) that Morphe Manager downloads. The pack is GPL-3.0; its LICENSE and NOTICE are kept.

## Status

Prepared on 2026-12-15 by the scheduled check as 0.0.20-lynx.1. NOT published. It waits for the original app file
Threads 458.0.0.54.164, arm64-v8a, 480dpi, build 512814873 (APKMirror; upstream's README gives its SHA-256 as
343f74e044f2ac08dd40f17c45fbc68b3faa194335c318c5f1f67f0ff8a45f31). The run could not fetch that file, so the bundle
has not been applied to it: `--validate` and the emulator start-up test are still to do (see "What was tested" and
"What was not tested"). The published release stays 0.0.19-lynx.1, which patches Threads 457.0.0.57.74 and keeps
working for people who stay on 457.

Needs Morphe Manager 2.11.0 or newer (patcher 2.9.0; Morphe Desktop 2.7.0 or newer on a PC), so update Manager on the
phone first. Patcher 2.9.0 now comes from Maven Central. Supports only Threads 458.0.0.54.164 (all ten APKMirror
variants are declared; the arm64-v8a builds are 512814858, 512814862, 512814873 and 512814883, and 512814873 is the
reference). Threads 457 is no longer supported by this version.

## Why it is here

The source was reviewed before it was copied, and Lynx CI builds the bundle from this folder, so what you
install is the code you can read here and not a file somebody else uploaded. It is its own Morphe source,
separate from the main Lynx Patches bundle.

## What Lynx changed

1. Removed the patch "Trust user-added certificates". It rewrote Threads' network security config so that
   certificates a user installs are trusted and Meta's certificate pins are overridden, which lets anyone who
   gets a certificate onto the phone read Threads' traffic. Deleted `TrustUserCertificatesPatch.kt` and its test,
   the settings row and status stub in the extension, its translation rows and its entries in
   `patches-list.json`, `provenance.json`, `README.md` and `scripts/resource-file-allowlist.txt`. In the 0.0.20
   merge upstream's `L10nTranslations.java` was taken as upstream wrote it and the feature's 30 rows (three strings
   in each of ten languages: ar, de, es, in, it, ko, pt-rBR, ru, tr, zh-rTW) were dropped again, in that file and in
   the ten `.tsv` tables; the README table says 39 patches with five off; `PatchFamilyTest` has no Trust name;
   `patches-list.json` is the Lynx side. Checked after the merge (2026-12-15): nothing of the patch is left in
   `patches/src`, `extensions/*/src`, `patches-list.json` or the translation tables, and none of its strings is in
   the built bundle (`classes.dex`, `extensions/threads.mpe`, `extensions/shared.mpe`). Left on purpose: its name in
   `CHANGELOG.md` history, in `sources/threads-sources.json` (upstream's census of other people's Threads patch
   packs, where two forks have a patch of that name; no build task or test reads it) and in one comment of
   `scripts/ResourceTableCheck.java`.
2. Removed `morphe-signing.pub`, the upstream author's public bundle-signing key. A Lynx bundle is not signed by
   the upstream author and must not publish their key. `patches/build.gradle.kts` ignores any signing key in
   the environment and does not read the key file when it is missing, and `BundleVerifier.kt` then checks that the
   bundle is unsigned. The bundle is published unsigned. Checked after the 0.0.20 merge: all three are still as
   they were, and the build verified the bundle as unsigned.
3. "Report a problem" (settings screen, Support) opens https://github.com/xhyxfxxc/lynx-patches/issues/new
   with the versions, phone and switches in the issue body, instead of the upstream author's issue form. Files:
   `ReportProblemForm.java` and two tests; the `contact` link in the `about` block of
   `patches/build.gradle.kts` points to the Lynx issues page too. The Ko-fi link, the source-code credit link and
   the release check (off by default, it only tells you that upstream released something) are unchanged.
4. Marked as a modified version: the bundle is named "HushThreads (Lynx build)", its source and website point to
   this folder, its author reads "SysAdminDoc, modified by xhyxfxxc" (the `about` block in
   `patches/build.gradle.kts`), `NOTICE` has a Lynx section on top of the unchanged original text (it names
   upstream 0.0.20), and this file was added (plus one line in `.gitignore` so git tracks it). Settings titles inside
   the app still say HushThreads.
5. Version and patch list: the build version is `0.0.20-lynx.1` and `patches-list.json` was regenerated for it (39
   patches, five off by default, none of them the removed one; the committed list differs from upstream's only by
   this version string and the missing Trust entry).
6. Build fix: the dependency checksum list (`gradle/verification-metadata.xml`) also accepts the Linux build of the
   Android resource tool aapt2, because upstream only builds on Windows and Lynx builds on Linux. With 0.0.20 the
   build uses aapt2 9.5.3-16666295 (Android Gradle plugin 9.5.3): `aapt2-9.5.3-16666295-linux.jar` is
   fa1014cb1431622d292ef55ba870e75882ea19987bec541698b912f446a2d08f, read on 2026-12-15 from
   https://dl.google.com/android/maven2/com/android/tools/build/aapt2/9.5.3-16666295/aapt2-9.5.3-16666295-linux.jar.sha256
   (Google's own published value). The 9.1.0 entry stays. The build needed no other checksum from Lynx.

README.md is the upstream text and still describes the upstream project, including its signed releases. A Lynx
bundle is not signed.

## New in 0.0.20 (plain words)

- Threads 458.0.0.54.164 only. The bundle needs Morphe Manager 2.11.0 or newer. Upstream says v0.0.19 is its last
  release for Threads 457.
- Six new patches, all in Manager's default selection. Only one acts without a switch: "Fix notification setup
  crash". Threads still carries an old way to sign up for notifications; on Android 12 and later it asks Android for
  something Android refuses there, which can crash Threads. The patch adds the flag Android wants (FLAG_IMMUTABLE on
  one old Firebase PendingIntent) and leaves the rest alone. Threads only takes that path when Google Play services is
  very old or turns down the newer way. The idea comes from Reseam's patches; no code of theirs is used.
- The other five new patches each start with their switch off: "Disable video looping" (switch "Play videos once" on
  the Feed page: a video stops on its last frame instead of starting over; forked from KazeXor's patch of that name),
  "Don't save recent searches" (Privacy; keeps searches out of Recent and stops Threads telling Meta which results you
  open), "Strip photo location and camera data" (Privacy; switch "Remove location from photos"; the photos you post go
  up without GPS and camera details, and the app works on a copy in its own cache, the original photo is not touched),
  "Hold to repost" (Posts; holding the repost button reposts at once instead of starting a quote; a tap still opens
  the menu) and "Hide notification prompts" (Appearance; hides the "Your notifications are off" card and the prompts
  after you share or reply; your notification permission stays as it is).
- "Hold to repost" has a known bug upstream (issue #39, priority P2): on some posts you never reposted the hold still
  opens the menu. The switch is off, so you only meet it if you turn it on.
- "Save photos and videos" can write a text file next to each video you save. Three switches decide what goes in
  ("Save the author with a video", "Save the post's text with a video", "Save replies with a video", with "Maximum
  replies" at 100 and "Reply depth" at 1); all are off. The file takes the video's name and is written into the
  shared Documents folder through Android's MediaStore, only when you press Save yourself with one of the three
  switches on. It holds public content only: the poster's username, the post's text and caption, and the replies
  Threads had already loaded (nothing is downloaded for it, so open the post first; replies also need "Filter
  comments" in the build). No account data, no network. Lynx keeps it as upstream ships it (opt-in, under the user's
  control, nothing leaves the phone).
- "Show exact post times" has a second switch, "Keep 3h or 2d too" (off, grey until the first is on).
- "Full size profile pictures" gets Copy username and Copy bio buttons under the picture (Copy bio only when the
  profile has a bio).
- A long press on "Font file" under Appearance removes the font you picked, so Threads goes back to its own font after
  a restart.
- Smaller changes: "Disable video autoplay" also holds videos on discovery cards; "Floating tab bar" no longer lets
  the round + button show through the bar as a faint box; settings search also reads each switch's patch name.
- Build and tooling: patcher 2.9.0 from Maven Central (the GitHub Packages repository is gone, so no token is needed),
  Gradle 9.9.4, the Morphe build plugin renamed to `software.morphe.patches` 2.3.0 (Plugin Portal), Android Gradle
  plugin 9.5.3, newer Bouncy Castle (1.87), Guava, Gson and annotation libraries, plus new docs and test scripts upstream
  that are not in the bundle.

## What the review found

Reviewed 2026-12-15 (`upstream-src\_audit\hushthreads-v0.0.20-review.md`, local, not in git; three read-only reviewers
and the main session; 171 files, +15,112 / -1,970). Verdict: safe, no critical or high security finding.
- Build files (read by the main session): patcher 2.8.2 to 2.9.0 now from Maven Central (its pom points at
  github.com/MorpheApp/morphe-patcher; Maven Central publishes only SHA-1 for it), GitHub Packages repository removed,
  the build plugin renamed to `software.morphe.patches` 2.3.0 (Plugin Portal), AGP 9.5.3, Gradle wrapper 9.9.4 (the
  wrapper jar and `distributionSha256Sum` equal Gradle's official values), library bumps. No new repository, plugin,
  task or download.
- The extension (reviewer A): no new network, cookie, token or message read; the only new sinks are the opt-in text
  file (MediaStore, Documents) and one query on its own MediaStore row. Nine new boolean switches, all off. Findings,
  all LOW: the Copy button has no try/catch, stripped photo copies stay in the app cache for up to 24 hours, and
  replies are kept in memory while the reply switch is on.
- The patches (reviewer B): 39 patches (upstream 40, with Trust), five off by default (the same five), six new, none
  removed, no default changed. No manifest, permission, component or network security config edit, no patch-time
  network or process. Suspected, unproven risks (LOW): new hard anchors in the default-on "Save photos and videos"
  (the text bridges), one single point of failure in TreeModels, a looser feed-cache discriminator, a relaxed
  register check, an unguarded read of the inline share-link field, and "Fix notification setup crash" throws if the
  legacy path is missing. Only `--validate` on the real app file decides these.
- Tests, scripts, docs, metadata, issues (reviewer C): no build-time script, download or secret; the dependency
  checksum list gained 147 artifacts (Google 96, Maven Central 45, Plugin Portal 3, and the unused GitHub Packages
  plugin app.morphe 2.2.0), no trust entry, verification stays on; the build blocker was the missing Linux aapt2 checksum (Lynx item 6).
  Issues: only #39; none about the 458 launch, sign-in or notifications. No text addressed to an AI. NOTICE adds
  credits (KazeXor GPL-3.0, Reseam AGPL-3.0 for an idea only).
- The main session's own search of the added extension lines for network, TLS, certificate and class-loading calls
  found only the two sinks above.

## What was reviewed and what was not

The source of the pack was audited for data leaving the phone, loaded code, permissions and build
behaviour before the first copy was made (2026-11-23), and again for every upgrade; no theft or hidden network use
was found. Not reviewed: anything inside Threads itself, and how Meta reacts to a patched app. No patched APK is
shared, only the patches.

## What was tested

Done on 2026-12-15 by the scheduled check (nobody at the PC, no phone, no emulator, no signed-in account). Evidence
files are in C:/Users/thoma/Morpheapp/out/threads/lynx-0.0.20/ (local, not in git).
- Build: `./gradlew :patches:generatePatchesList :patches:buildAndroid -Pversion=0.0.20-lynx.1 --no-daemon` with JDK 21:
  BUILD SUCCESSFUL in 1 min 28 s with dependency verification on (nothing failed; the only checksum Lynx added is the
  Linux aapt2 one of item 6). The bundle check passed (39 patches, all three code parts non-empty, unsigned). Bundle
  `patches-0.0.20-lynx.1.mpp`, 2,537,425 bytes, SHA-256
  c32f2ec5966d2f0b518147363f15e796e33f4d0f32e2ce685dbed72a49c2eaf0. The tree had uncommitted Lynx edits when it was
  built, so the build stamped the bundle with 0 instead of the commit time; only `META-INF` stamps differ from a CI
  build. A plain build, not `--rerun-tasks`. The regenerated `patches-list.json` differs from the merged one only in
  its version string (v0.0.20-lynx.1): 39 patches, 5 off by default (Change app name, Change package name, Change
  version code, Custom launcher icon, Remove share targets), no Trust entry, every patch declares only Threads
  458.0.0.54.164.
- Dependency checks that the build cannot make: the patcher `io.github.morpheapp:morphe-patcher:2.9.0` comes from
  Maven Central, which publishes only SHA-1. The three downloaded files hash to the published SHA-1 values: jar
  44b7921ae83e5a397b0dff518275609a0e2a4ddb, module e91d7e0ffcbb03d2e7ece81cc7ae523e5647a331, pom
  38081ff3d2899254ca626ea39588b515cf830fcc; their SHA-256 values (jar e84ed02e...8b0e8, module 5ea2f8ab...ded6aca,
  pom 0b73069c...1e2f0) equal the ones in `gradle/verification-metadata.xml`. The build plugin
  `software.morphe:morphe-patches-gradle-plugin:2.3.0` jar has SHA-1 fd5753bb3ec6d32bb8ed51c0df3dc9c022a110f9 (the
  value the Plugin Portal publishes) and SHA-256 ab80d1936724f7ea4f77cb2752fc6d1a905291e64a4ddeb0e47ddd9ce85b6b2b,
  equal to the metadata.
- Web names in the bundle (`tools/bundle_hosts.py`, against the published 0.0.19-lynx.1 asset, 2,350,959 bytes):
  added 0, removed 0. The new text-file feature and the other new patches add no host.
- Unit tests, `:patches:test` with JDK 21 (it runs two parts; 1 min 38 s): the main part 26 classes, 151 tests, 0
  failed, 0 skipped; the fixture part 53 classes, 258 tests, 0 failed, 216 skipped because HUSHTHREADS_FIXTURE_DIR
  is unset (the Threads 458 app file is missing; the other 42 ran). Extension tests with JDK 25
  (`:extensions:threads:testDebugUnitTest`, 4 min 46 s): 108 classes, 1,259 tests, 0 failed, 1 skipped
  (`Mp4JoinTest.ffmpegReadsAndDecodesTheJoinOfRealTracks`: ffmpeg is not installed here, the same skip as for 0.0.19).
  No failure at all, so nothing to compare with the earlier runs. Test review: no Lynx test was added, changed or
  removed in this step. The Lynx pins are still there and pass: `ReportProblemFormTest` and the report-a-problem test
  in `SettingsNavigationTest` check the Lynx issue address, `PatchListNamesTest` holds `patches-list.json` to exactly
  the patches in the source (so a returning Trust patch would fail it), and `PatchFamilyTest` and
  `DefaultSelectionPolicyTest` carry no Trust entry. None became redundant.

## What was not tested

- `--validate` of the bundle on the Threads 458.0.0.54.164 app file (not on this PC), so it is not known that every
  default patch applies. This is the main open point: the LOW suspected risks above are decided only there.
- The emulator start-up test, and any run on a phone.
- The static checks on the patched app (permissions and exported components against the original, the link-handling
  check), because there is no patched app yet.
- Signed-in screens, and the new features in use (Hold to repost, the text file, photo stripping, notification
  prompts, recent searches).
- The 216 fixture tests that read the app file.

## Known problems that are not fixed

- The pack makes the re-signed Threads accept its own signing key in place of Meta's, so it is only as private as
  the key Morphe Manager signs with (audit F1). Keep that key to yourself.
- Meta may detect a patched Threads, and the Threads account is shared with Instagram, so a ban can reach both.
- Upstream issue #39 (P2): "Hold to repost" still opens the menu on some posts that were never reposted. Its switch
  is off.
- Suspected and unproven start-up risks from the audit (section 5) and the 0.0.20 review:
  - P1-1: a failure in the first call the pack makes when Threads starts is not caught and could stop Threads at launch.
  - P1-2: two hooks every build needs are strict, so any Threads build other than 458.0.0.54.164 fails the whole patch run.
  - P1-3: "Disable analytics" sends Threads' uploads to a dead local address, which could cause endless retries.
  - P1-4: the hook at app start could be skipped on one code path.
  - P1-5: one patch picks a scratch register in a way that ignores catch handlers.
  - New in 0.0.20: hard anchors in the default-on "Save photos and videos" text bridges, one single point of failure
    in TreeModels, and "Fix notification setup crash" throws if Threads' legacy notification path is missing.

## How to build

In Git Bash, from `packs/threads` (JDK 21 and the Android SDK; the patcher comes from Maven Central now, so no GitHub
token is needed any more, and the two `GITHUB_*` exports below are harmless):

    export JAVA_HOME="C:/Users/thoma/.jdks/temurin-21.0.13" ANDROID_HOME="C:/Users/thoma/Android/Sdk"
    export GITHUB_ACTOR=xhyxfxxc GITHUB_TOKEN="$(gh auth token)"
    ./gradlew :patches:generatePatchesList :patches:buildAndroid -Pversion=0.0.20-lynx.1 --no-daemon

The bundle is written to `patches/build/release/patches-0.0.20-lynx.1.mpp`.

## How to add it to Morphe Manager

On the phone: Sources, plus, paste

    https://raw.githubusercontent.com/xhyxfxxc/lynx-patches/main/packs/threads/patches-bundle.json
