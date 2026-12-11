# Piko for X (Lynx build)

## What this is
Patches for the X app (Twitter, package `com.twitter.android`) in two sets: the old patches for X 12.19.1-release.0
and, new in 3.12.0, "NewX" for the rewritten X app (12.45.1-prod.01, 12.46.1-prod.01, 12.47.0-prod.01 and
12.48.1-prod.01). They are Piko 3.12.0 by crimera (https://github.com/crimera/piko, commit 969c49f), reviewed and
changed by Lynx.
Lynx version: 3.12.0-lynx.1. Piko also patches Instagram: that half was not reviewed and is not in this
pack, so this bundle patches X only.

Terms: a patch is code that runs on the PC and rewrites the app; the extension is Java code added to the
app that runs inside it; the bundle is the built .mpp file; a fingerprint is how a patch finds its place.

## Why it is here
A reviewed copy of Piko's source (GPL-3.0), built by Lynx CI from this folder, so the bundle is what was
read and not the upstream author's binary. The changes below are on top of it.

## New in 3.12.0 (against 3.11.1)
- NewX: 53 patches for the rewritten X app, built for 12.45.1-prod.01, 12.46.1-prod.01, 12.47.0-prod.01 and
  12.48.1-prod.01. 48 are on by default as upstream ships them; Lynx turns "NewX: Translator" off, so 47.
- Old patches (X 12.19.1): "Fix 20 photos support" (checked in the review against the 12.19.1 code), and "Spoof
  client version" is now part of upstream's own release (Lynx 3.11.1 had added it from an upstream commit).
- The old patches now use scratch registers of the patcher, so they need patcher 2.8.2 (see Known problems).
- Upstream's build now downloads two libraries by crimera as prebuilt binaries; Lynx builds them from source.

## What Lynx changed
1. Builds without the Instagram half: `DisableAutoScrollPatch.kt` has its own copy of a small helper
   (`twitter/utils/Utils.kt`), `DisablePlayStoreUpdates.kt` and `CheckString.kt` no longer mention Instagram.
2. Removed the translator provider "Google translator V2" (`GTranslateV2.java`). It sent the text of posts
   to ftapi.pythonanywhere.com, a private person's free hosting account. A saved setting that pointed at it
   now uses the default provider (Google). Audit F2.
3. Removed the patch "Log server response" (`ResponseLogger.java`, patch, settings, strings). Switched on, it
   wrote every server answer, direct messages and logins included, to a file in the public Download folder. F4.
4. Removed the patch "Show changelogs" (`Changelogs.java`, its patch, settings and strings, and the HTTP
   helper classes only it used). On by default, it downloaded CHANGELOG.md from the upstream author's GitHub
   branch and showed it with clickable links. Audit F3.
5. "Native reader mode" is not selected by default (`default = false`, as "Export all activities" is). Its
   code is unchanged. It loads posts from the third-party site twitter-thread.com into a web view. F1.
6. Fixed a start-up crash: one malformed saved feature flag (for example after restoring a wrong file) made
   X crash at every start. `FeatureSwitchPatch.java` and `FeatureFlagsFragment.java` skip such entries;
   `RestorePrefFragment.java` keeps only well-formed entries. Audit section 5.
7. Made three fingerprints exact so that strict validation passes (Morphe Manager does not validate and
   silently takes the first match): `TweetEntityPatch.kt` (tweet text class, matched two classes; seven
   patches depend on it), `HideFABPatch.kt` (also matched the pack's own extension class) and
   `DefaultReplySortingPatch.kt` (matched three methods, now one).
8. Added upstream's later fix "Spoof client version" (Piko commit 8d265d8, by the Piko authors): two new
   files, unchanged (from 3.12.0 on it is in upstream's own release and Lynx takes upstream's file). It fixes the "Update Required" screen in X Chat (direct messages) by reporting a newer
   app version (12.44.0-prod.01) on X Chat requests only. It shows under the category "Old patches".
9. Marked as a modified version: bundle name, source, website and author in `patches/build.gradle.kts`, a
   Lynx section at the top of `NOTICE` (Piko's text unchanged), and this file. `patches-list.json` regenerated.
10. The link `https://x.com/r/status/<id>` opened the reader mode web view even with its patch off. It now
   does so only when the patch is applied and its switch is on (`DeepLink.java`); otherwise X handles the link.
11. A link without a host crashed the custom link handler (audit F9). `HandleCustomDeepLinksPatch.java` skips it.

Changes for 3.12.0-lynx.1:
12. Builds the two crimera libraries from reviewed source (`VENDORED.md`). Upstream's build took
    `piko-patches-library` 0.11.0-dev.1 (a pre-release) and `morphe-bytecode` 0.1.5 as prebuilt binaries from
    crimera's GitHub Packages, with the build token sent to crimera. Lynx read the source at the exact tags (both
    SAFE) and vendors it: `piko-patches-library-lib/` (commit 9738a181) and `morphe-bytecode-lib/` (commit
    bd967b65), byte-identical to the tags except `piko-patches-library-lib/settings.gradle.kts` (its crimera
    repository block is removed). `settings.gradle.kts` has no crimera repository any more and fails the build
    with a clear message if a library folder is missing. Build plumbing the composite needed: `:patches:jar`
    depends on the jar tasks of the included builds (`patches/build.gradle.kts`; the Morphe plugin copies those
    jars into the bundle without declaring it), and the compile-only stub `extensions/newx/stub` uses compileSdk
    36 like the other extension modules (platform 34 is not installed). The bundle code does not change with the
    stub setting.
13. Removed the new animalsniffer plugin (root plugin line, patches plugin, the gummy-bears signature dependency
    and the `dependsOn` wiring): a pass or fail API check at build time, nothing of it is in the bundle.
14. NewX "Crash logs": the next start after a crash no longer copies the crash report to the public Download
    folder (`NewXCrashHandler.showPendingCrash`; `exportToDownloads` and `exportWithMediaStore` deleted). The
    report is not sanitized. The private file, the toast and the notification with Share and Copy stay.
15. "NewX: Translator" is off by default (`default = false`, `unsupportedOnMount(default = false)`, as "NewX: Browse
    tweet object"). A tap on Translate sends the text of the post to translate.googleapis.com. Code unchanged;
    switch it on in Morphe Manager.
16. "NewX: Enable quality-of-life feature flags" no longer forces `grok_android_analyze_timelines_enabled` on: the
    patch description names no Grok feature. Its other flags are unchanged.
17. Removed upstream's new Instagram test (`OriginalSignersPatchTest.kt`) and excluded it in `packs/packs.json`, so
    the next sync does not bring it back.
18. New test `patches/src/test/kotlin/app/crimera/patches/lynx/LynxNewXChangesTest.kt` pins changes 14, 15 and 16.

## Shipped as upstream ships it (Lynx did not change these)
- "Unlock downloads" and "Unlock color customization" (NewX) make X's Premium checks answer true on the device only,
  the same kind of local switch as the old patches' Premium features. X could notice.
- "Show sensitive media" is on by default.
- Bookmark folders: "Auto-bookmark posts on X" bookmarks the post on your X account when you tap it (an account
  action, on a tap only).
- "Server error logging" is off by default, as upstream ships it.

## What was reviewed and what was not

For 3.12.0 the changes since 3.11.1 and the two crimera libraries were read by four reviewers and re-checked by
the main session (`_audit/piko-v3.12.0-review.md`): SAFE WITH CHANGES for the extensions, the patches and the
build files (the changes are listed above), SAFE for both libraries. No text addressed to a reviewer or an AI was
found. Not reviewed: the compiled X app itself and what X's servers do with the new requests.

The X half was audited, partly by reading and partly by search (`_audit/piko-report.md` in the Morpheapp
work folder): no code found reads cookies, tokens or messages and sends them anywhere. The Instagram half
was not audited and is not here.
Instagram-only helper code inside `extensions/shared` is still in the bundle but nothing in X calls it.
The Morphe library classes inside the bundle were only scanned.

## Known problems that are not fixed
- Some phones are refused at sign-in with "use the official app" (Google Play Integrity; upstream issues
  2075, 2092, 2029). It cannot be fixed in the pack.
- The old patches support only X 12.19.1-release.0; NewX supports the four builds named at the top. Upstream's
  development branch is already moving NewX to 12.49.0 and 12.50.0 and dropping 12.45.1 and 12.46.1 (not released).
- The old patches now need patcher 2.8.2, that is Morphe Manager 2.10.2 or newer (Morphe Desktop 2.6.3 or newer).
- NewX crash logging (upstream #2536): the hook sits in the branch for X's isolated process on 12.48.1, so the
  handler may not install there. It fails soft.
- NewX (upstream #2459 and #2451): links from other apps and notification taps open the Home timeline. #2460: the
  "Disable automatic timeline refresh" switch does not work. #2450: the timeline position jumps. Smaller NewX bugs:
  #2498, #2523, #2532.
- NewX feature flags: the feature switch store throws on every lookup if a restored or hand-edited backup holds a
  malformed entry. Only a malformed file does this; the in-app import checks first. Not fixed (the old patches got a
  fix for the same kind of file, change 6).
- The translator sends the text of a post to Google when you tap Translate (old patches; NewX only if you switch its
  Translator on).
- With NewX logging switched on (off by default) download diagnostics are appended to `Download/piko-download-log.txt`.
- "Import/Export login token" can copy the account's login token to the clipboard or a file when you use it.
- Several patches switch on paid (Premium) client features locally, which X could notice.
- The old patches write crash logs to the public Download folder (NewX no longer does, change 14).
- The "source label" option waits on the main thread (off by default).
- "Spoof client version" tells X Chat's servers a different app version than the real one.

## How to build

```
export JAVA_HOME="C:/Users/thoma/.jdks/temurin-21.0.13" ANDROID_HOME="C:/Users/thoma/Android/Sdk"
export GITHUB_ACTOR=xhyxfxxc GITHUB_TOKEN="$(gh auth token)"
cd packs/x
./gradlew :patches:buildAndroid -Pversion=3.12.0-lynx.1 --no-daemon
```

Output: `patches/build/libs/patches-3.12.0-lynx.1.mpp`. Optional check: `:patches:checkStringResources`. The build
needs the folders `piko-patches-library-lib` and `morphe-bytecode-lib` (see `VENDORED.md`).

Build note: during the first local build Gradle auto-installed Android SDK platform 34 (the stub `extensions/newx/stub`
asked for it). The stub now uses compileSdk 36 and the platform was deleted again, so the build needs no SDK download.

## Tests

Validation of 3.12.0-lynx.1 on 2026-12-11 (Morphe Desktop 2.6.3, `--validate`, JDK 21, no `-f`). Bundle
`patches-3.12.0-lynx.1.mpp`, sha256 `0444c1db60979cfe94fba2044f886cfb6d0f9378fa054598f5c74115ac031b55`, built from
commits 23771b5b0 (sync), 998f20782, 422b02fce and a1498e23a with `-Pversion=3.12.0-lynx.1`.

App files (APKMirror, checked by the D2 step: hash, version and signer; the signer was read again with apksigner):
- Old half: `com.twitter.android_12.19.1-release.0-312191000_4arch_7dpi_24lang_39a6836c92f41a93acaa05d052b8d62c_apkmirror.com.apkm`,
  154,794,766 bytes. Signer certificate SHA-256 0fd9a0cfb07b65950997b4eaebdc53931392391aa406538a3b04073bc2ce2fe9.
- NewX: `com.twitter.android_12.48.1-prod.01-312481001_1arch_2dpi_24lang_2feat_4bb8921f6271a1bf65c655ce1c526a2d_apkmirror.com.apkm`
  (arm64-v8a, 480-640dpi, Android 10+), 117,574,523 bytes. Same signer certificate SHA-256 as the 12.19.1 file
  (0fd9a0cf...2fe9; apksigner shows it as O=Twitter, Inc.).

Validate (`--validate`, strict fingerprints; no SEVERE or Exception line in any log):
- Old half on 12.19.1: 71 patches applied, 0 failed. The released 3.11.1-lynx.1 applied 70 on the same file. New:
  "Fix 20 photos support". Removed: none ("Spoof client version" applied in both). Off by default and skipped:
  Bring back twitter, Dynamic color, Native reader mode, Export all activities. The 53 NewX patches are skipped as
  incompatible with 12.19.1.
- NewX on 12.48.1: 48 applied, 0 failed: the 47 default NewX patches (every one of them; this equals the default set
  of `patches-list.json`) and "Disable Play Store updates". Off by default and skipped: NewX: Restore Twitter
  branding, Browse tweet object, Clone, Server error logging, Hide post dividers, Translator. All old patches are
  skipped as incompatible with 12.48.1.
- NewX with "NewX: Translator" switched on (`-e "NewX: Translator"`): 49 applied, 0 failed (the 48 above plus the
  Translator).

Manifest (aapt2 `dump xmltree`, permissions and components; files `manifest-*.txt` in the work folder):
- Old half, patched 3.12.0-lynx.1 against patched 3.11.1-lynx.1: no difference at all (72 uses-permission lines, 704
  items, exported flags and intent filters identical). Against the original 12.19.1 the patched app has, as in
  3.11.1: 90 disabled launcher aliases `app.morphe.extension.twitter.appicon0` to `appicon89` (enabled=false) and one
  more intent filter on `UrlInterpreterActivity` (the link hosts of "Handle custom twitter links").
- NewX, patched 12.48.1 against the original 12.48.1 `base.apk`: no permission added or removed (55 uses-permission
  lines before and after). Added components, all `exported=false` and without an intent filter:
  `NewXSettingsActivity`, `FolderPickerActivity` (activities); `NewXCrashCopyReceiver`, and the download
  notification receivers `CancelReceiver`, `DeleteReceiver`, `RetryReceiver` (receivers). Nothing added is exported
  or has an intent filter. The manifest with Translator on is identical to the default one.
- Neither original nor patched manifest sets `android:networkSecurityConfig`, so there is no network security file
  to compare. `usesCleartextTraffic=true` is X's own setting in the original NewX and in the patched one (unchanged).

Hosts (`tools/bundle_hosts.py`, 3.11.1-lynx.1 against 3.12.0-lynx.1; 11 added, 0 removed). All are in the NewX
extension unless noted:
- NewX Translator providers (code runs only if the Translator patch is switched on; it is off by default):
  api-free.deepl.com and api.deepl.com (`DeepLProvider`), api.openai.com and libretranslate.com (default URLs in
  `TranslatorFragment$ProviderForm`). api.deepseek.com, openrouter.ai and localhost occur only in one hint text of
  that form ("Any OpenAI-compatible API, e.g. https://api.deepseek.com, https://openrouter.ai/api/v1,
  http://localhost:11434/v1"). translate.googleapis.com and api.fxtwitter.com are in the bundle but are not new.
- X media hosts: twimg.com and video.twimg.com (`InlineDownloadButton`, `ProfilePhotosGallery`, `DownloadRemuxer`).
- `shared.mpe`: aomedia.org and developer.apple.com are identifier strings (`https://aomedia.org/emsg/ID3`,
  `https://developer.apple.com/streaming/emsg-id3`) in the `EventMessage` class of the bundled media3 code, not
  addresses the code connects to.

Emulator start-up test (`tools/emu_smoke.py`, emulator-5584 only, AVD lynx_packs, nothing answered on screen):
- Old half (12.19.1 file and the patched app): `VERDICT: PASS (exit 0)`. original: installed=yes running=yes
  fatal=0 anr=0 class_errors=0 tag_lines=0; patched: installed=yes running=yes top=XLiteActivity (under
  GrantPermissionsActivity) fatal=0 anr=0 class_errors=0 tag_lines=4. The patch code logged (tags `morphe` and `piko`,
  default tag filter).
- NewX (12.48.1 file): first attempt exit 1 (tool error: the emulator did not finish booting within 420s), second
  attempt `VERDICT: UNUSABLE (exit 3)`: the original 12.48.1 itself crashes on the emulator
  (`FATAL EXCEPTION: main`, `couldn't find DSO to load: libyoga.so` in X's own SoLoader, before any patch), so the
  patched app was skipped. There is NO start-up evidence for the NewX patched app on the emulator; NewX was
  validated (all default patches apply on 12.48.1) and its manifest was checked, nothing more.

Unit tests (2026-12-11, `out\x\lynx-3.12.0\test-*.log`): patches 124 passed, 0 failed; NewX extension 285 passed, 0
failed; vendored libraries 74 (piko-patches-library-lib) plus 19 (morphe-bytecode-lib) passed; tools 204 passed.

Not tested: signed-in screens of either half; the NewX patched app on any device or emulator (see above); NewX on
12.45.1, 12.46.1 and 12.47.0 (only 12.48.1 was validated).

## How to add it to Morphe Manager

On the phone: Sources, plus, paste
`https://raw.githubusercontent.com/xhyxfxxc/lynx-patches/main/packs/x/patches-bundle.json`
