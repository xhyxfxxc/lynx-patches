# Lynx Patches: working rules

Lynx Patches is a public fork of Loki Patches by Lokesh Sparrow
(https://github.com/lokesh-sparrow/loki-patches), forked on 2026-11-21 at upstream v3.4.0
(commit 255e485). Patches for use with Morphe. Repo: https://github.com/xhyxfxxc/lynx-patches.

## License duties (GPL-3.0-or-later plus NOTICE section 7 terms; owner decision 2026-11-21)

- Keep the line "Loki Patches by Lokesh Sparrow" in the README, in NOTICE and in the in-app
  About/Credits screen. Never remove or reword the upstream NOTICE sections; Lynx adds its own
  section above them.
- The product name is "Lynx Patches". Never use "Loki" or "Morphe" as (part of) the product
  name. "Based on Loki Patches" and "for use with Morphe" are fine as descriptions.
- Never present upstream code as our own. Keep every existing `Copyright (C) 2026 Lokesh Sparrow`
  header. New files may carry `Copyright (C) 2026 xhyxfxxc`.
- Share patches only, never patched APKs.

## Keep upstream merges cheap

- Only user-visible branding was renamed. Internal identifiers stay as upstream named them:
  packages `app.loki.*`, classes like `LokiLog`, resource names `loki_logo` / `loki_glyph`,
  manifest keys `app.loki.menu.*`, Logcat tag "Loki", URL scheme `lokipatches://`, backup
  format id `loki-patches-settings`, shortcut id `loki-patches`. Do not rename them.
- The extension package `app.linkedin.extension` and the Gradle namespace of the same name are historical: LinkedIn
  is gone (2026-12-07), the package now holds the settings screen every patched app shares. Do not rename them.
- The bundle name "Lynx Patches" in `patches/build.gradle.kts` (`about { name }`) must match the
  manifest Name check in `MenuPatch.kt`.
- Sync: `git fetch upstream` then `git merge upstream/main` (merge commit, never rebase or
  force-push). Upstream tags are not fetched (`remote.upstream.tagOpt --no-tags`) because our
  version numbers diverge from theirs.
- Every patch that lists a `get(...)` resource folder calls `decode(...)` first (patcher 2.x decodes on request;
  `tools/audit.py` checks it). Lynx added these calls to upstream files; if upstream fixes one itself, take theirs.
- Merged so far: Loki v3.10.1 (9a75565a2, 2026-12-22). Left out on purpose: Tasker ("Unlock Tasker" is a paid
  unlock; delete `patches/.../app/tasker/` and its apps.json, icon, docs, HostPages, PatchBlurbs, MenuInfo and
  UpdateChecker lines again if a merge brings it back; `LokiRows.taskerAdd` and friends stay, ADM and TrackChecker use
  them). Left out on purpose too: LinkedIn (owner decision 2026-12-07: "the LinkedIn job and the whole LinkedIn
  source should be removed from lynx."). A Loki merge brings it back as modify/delete conflicts on
  `patches/src/main/kotlin/app/linkedin/patches/` and on the LinkedIn-only classes of
  `extensions/extension/src/main/java/app/linkedin/extension/` (CopyTextPatch, Diagnostics, DocumentPdf,
  DoubleTapPatch, DownloadMediaPatch, Downloads, ExpandPostsPatch, FeedSwipe, GmsCoreCheck, HideAdsPatch, I18n,
  LinkCleaner, LokiPatches, MaterialYou, MediaItem, MenuIconIds, MessagingPatch, NavPanelPatch,
  OpenLinksDirectlyPatch, PostActionActivity, PostCommentary, PostMenu, PremiumTakeover, Proto, ProtoEdit,
  ProtoScanner, Reflect, ScreenshotPatch, SduiComponentFilter, SduiMediaDownload, Settings, SettingsShortcut,
  ShareLinkPatch, ShortLinkResolver, TextSelectionOverlay, TrackingPatch, VideoFit, ViewerChrome, WhatsNew), on
  `extensions/extension/src/main/translations/` and `.github/ISSUE_TEMPLATE/translation.yml` (the translation
  system served only the LinkedIn screen), plus LinkedIn rows in shared classes (`SettingsActivity`, `PatchBlurbs`,
  `PatchSwitches`, `UpdateChecker`, `HostPages`, `LokiShortcut`, `APPS_WITH_OWN_AD_REMOVAL` in
  `RemoveAdsAndTrackersPatch.kt`, the `about` description in `patches/build.gradle.kts`) and in `apps.json`,
  `assets/icons/com.linkedin.android.svg`, `docs/apps/linkedin.md` and `tools/target_watch.json`. Delete the files
  again and drop only the LinkedIn rows from the shared classes; on `SettingsActivity` keep ours (it is the shared
  screen only, with no LinkedIn pages) and take only upstream changes to the shared parts. `tools/audit.py`
  (`check_no_linkedin`) fails while any of it is back. Left out on purpose too: Gboard (owner decision 2026-12-01:
  "i actually don't need that gboardwu any more", "also remove that from lynx"). A merge brings back
  `patches/.../app/gboard/`, `patches/src/main/resources/gboard/`, the extension's `Gboard*.java` and `LokiAudio.java`,
  `docs/apps/gboard.md`, its icon and apps.json entry, and Gboard parts of `SettingsActivity`, `HostPages`,
  `IconDrawable` (WRENCH), `PatchBlurbs`, `PatchSwitches`, `MenuInfo`, `UpdateChecker`, `LokiSwitches`, the universal
  patches and the bundle description; delete them again (`check_no_gboard`). Switched off on purpose too: Google Photos
  "Move to free storage" (2026-12-22, it can lose photos: Pause does not hold, an unknown quota counts as free, the
  downloaded original is not verified). `PhotosFreeMove.SWITCHED_OFF` and the dropped `freeMoveManifest` dependency
  stay through merges (`PhotosFreeMoveOffTest`); revisit when upstream fixes those three. Upstream commits that must not show in Lynx release notes
  are listed in `.github/release-notes-skip.txt` (full hashes, `tools/test_release_notes.py`). A new upstream app
  list or patch list needs Lynx's own apps added
  (`APPS_WITH_OWN_AD_REMOVAL`, Patch status in `PatchBlurbs`/`PatchSwitches`, `HostPages`, `MenuInfo`,
  `UpdateChecker.appNames`).
- On conflicts: take upstream's logic, keep our brand strings, URLs, credits and logo. For the
  generated files (CHANGELOG.md, patches-list.json, patches-bundle.json, the README blocks
  between the START/END markers) keep ours; the next release regenerates them.
- After every merge, rebrand anything new:
  `grep -rn -e "Loki Patches" -e "lokesh-sparrow/loki-patches" --exclude-dir=.git --exclude=NOTICE --exclude=CHANGELOG.md .`
  must only show the intended credit lines.

## Upstream check (on demand only; owner decision 2026-11-21)

Lynx is for the owner's own use. Never sync upstream automatically. When the owner asks to
"check upstream":
1. `git fetch upstream`, then `git log --oneline main..upstream/main` and
   `git diff --stat main...upstream/main`.
2. Summarize for the owner in plain words: fixed fingerprints, new patches, other apps.
3. Merge or cherry-pick (`git cherry-pick -x`) only what the owner picks, rebrand per the rules
   above, build, run `tools/audit.py`, then commit and push.

Amazon Shopping has two sources of its own. Its patches were ported by hand on 2026-11-21 from
rushiranpise/morphe-patches v1.23.1 (GPL-3.0; credited in NOTICE and the in-app Credits) into
`app/amazon/patches/` and `app/amazon/extension/`, and its ad-hiding rules follow `lists/static.txt` of
hxreborn/amznkiller (GPL-3.0). Neither is a git remote (different layout). Our Amazon code has since
diverged (clone support, link policy, dark mode, autoplay, manifest permissions, price history card), so
never copy their files over ours: an upstream change is read and rewritten by hand. Owner decision
2026-11-23: these two sources are checked by the scheduled run ("check Amazon Shopping in the same way
(cyber, bug fix, publish etc)"). `python tools/port_watch.py check` compares the newest stable release of
each source with the one recorded as reviewed in `tools/port_watch.json`; the order of work is section F
of `packs/PROCESS.md`. Only updates of the ad-hiding rule list are taken from upstream, and a scheduled
run may publish those by itself (`AD_SELECTORS` in `AmazonHelper.java`, every entry checked by
`tools/audit.py`). Upstream code is not ported: its changes are only noted in the port log. Owner decision
2026-11-23: "given the code for amazon is our own, we will just keep it that way. next time if an update
is required, we will do our own code upgrade with a newer version app." An Amazon release is a Lynx bundle
release (`fix(amazon):` or `feat(amazon):`).

## Packs: other authors' patch packs, published as separate sources (owner decision 2026-11-23)

- `packs/<name>/` is a source snapshot of someone else's Morphe patch pack plus our changes. Each pack keeps
  its own Gradle build and is released by `.github/workflows/pack.yml` as its own Morphe source
  (`packs/<name>/patches-bundle.json`, written only by that workflow). Registry: `packs/packs.json`.
  How-to and filter rules: `packs/README.md`. They are not part of the Lynx bundle and not built by the root build.
- Packs: facebook (Hushfacebook), instagram (HushGram), threads (HushThreads),
  waze (bearinmind patches, Waze files only), x (Piko, X half only). All GPL-3.0.
- Commits that touch packs are `chore(pack-<name>): ...` or `chore(packs): ...`. Never `fix:` or `feat:` there:
  those would publish a new Lynx bundle.
- Review gate: `python tools/pack_sync.py sync <name> <tag>` merges a new upstream version but never commits.
  Read the upstream diff it writes to `build/pack-sync/` for anything that sends data off the phone, loads code,
  adds permissions or exported components, or changes the build, and only then commit. Never run a pack's build
  on code that has not been reviewed. The first audits (2026-11-23) are in
  `C:\Users\thoma\Morpheapp\upstream-src\_audit\` (local, not in git); upgrade reviews are saved there as
  `<pack>-v<version>-review.md`.
- Everything we changed in a pack is listed in `packs/<name>/LYNX.md`; keep it current.
  `python tools/pack_sync.py diff <name>` shows the exact difference from upstream.
- Release a pack: raise `version` in `packs/packs.json` (`<upstream version>-lynx.<n>`), apply the built bundle
  with Morphe Desktop `--validate` to the original APK in `apks\` (every default patch must apply), run the emulator
  start-up test (`tools/emu_smoke.py`; a signed-in test on the S25 only when the owner asks), ask the owner before
  a pack's first release, then `gh workflow run Pack -R xhyxfxxc/lynx-patches -f pack=<name>`.
- License duties: keep each pack's LICENSE and upstream NOTICE text, name it "<Upstream name> (Lynx build)",
  never publish upstream's own `patches-bundle.json` or signing key from our folders.
- CI lessons (2026-11-23): dispatch one Pack run at a time and wait for it (`gh run watch`), because the workflow's
  concurrency group cancels older queued runs. A Maven Central `429 Too Many Requests` or any other download error
  in the build is transient: run it again. The three Hush packs (facebook, instagram, threads) are built upstream
  only on Windows: when a dependency change fails Gradle dependency verification on Linux CI, add the Linux
  artifact's checksum as published by its vendor to that pack's `gradle/verification-metadata.xml`; never switch
  verification off.
- After a pack release: check that
  `https://raw.githubusercontent.com/xhyxfxxc/lynx-patches/main/packs/<name>/patches-bundle.json` answers 200,
  download the asset (`gh release download pack-<name>-v<version> -R xhyxfxxc/lynx-patches`) and confirm its
  `classes.dex` and `extensions/*` are byte-identical to the bundle that was validated and tested (only `META-INF`
  build stamps and CRLF/LF in text files may differ), then update the Packs table in `packs/README.md`. The Lynx
  Patches release must stay the one marked Latest.
- One-tap add link (checked in Morphe Manager 2.7.0):
  `https://morphe.software/add-source?github=xhyxfxxc/lynx-patches/tree/main/packs/<name>&name=<label>`. Manager
  shows the bundle's own name ("<Upstream name> (Lynx build)") once the source has loaded.
- The pattern for every pack (adopt, review, fix, publish, upgrade when upstream has something new) is the
  runbook `packs/PROCESS.md`; follow it for "add this pack" and "upgrade <pack>" requests. Its briefs are in
  `packs/briefs/`, the bundle comparer is `tools/zipcmp.py`, the phone helpers are in `tools/phone/`. Owner
  decision 2026-11-23: keep this pattern; the packs stay separate sources because that keeps each pack's upgrade
  and review path simple.
- Roles for this work: the main session (Claude Fable 5.2 or Claude Opus 5.5) plans, reads the build files,
  re-checks review claims in the code, decides, runs the tests and the releases; Sonnet 5.5 sub-sessions do all
  bulk reading and every change to files in the repo. Commit trailers name the model that wrote the commit.
- Scheduled check (owner decisions 2026-11-23): every second day at 03:00 the desktop-app scheduled task
  `lynx-pack-upstream-check` runs `python tools/pack_sync.py check` and, for a pack whose upstream has a new stable
  release that is at least 24 hours old, section E of `packs/PROCESS.md`. Its main session is Claude Opus 5.5 and
  the execution is done by Sonnet 5.5 sub-sessions. Since 2026-12-11 (owner: "automatically adapt to the latest
  versions going forward and publish them whenever you can; but note if there are any cons. Persist it in future
  schedules and go ahead.") an unattended run publishes every pack upgrade that passes the gates: it resolves merge
  conflicts (Lynx changes kept), applies the policy table, ships new upstream features as upstream ships them, turns
  a confirmed P0/P1 default-on patch off by default, and builds any prebuilt dependency from reviewed source; it
  parks only on a STOP of section E rule 4 (security findings the table cannot settle, unreviewable binaries, a
  failed gate) and names every decision it took in its final message. (2026-11-23 to 2026-12-10 it published only
  clean updates.) Owner, 2026-12-13: x NewX upgrades are published without a start-up test, because the emulator
  cannot start any arm64-only X build (section E, rule 4). A scheduled run never uses a phone (the emulator start-up test
  `tools/emu_smoke.py` stands in) and takes no pre-releases. Owner decisions 2026-11-30:
  `python tools/target_watch.py check` shows which upstreams target a version of the official app NEWER than every version ours has (an older build it still lists
  is not a target), and for a pack it is upgrading a run may fetch, without
  asking, exactly two things by section D2: the original app file of the exact version and build (APKMirror
  through the owner's Chrome, signature checked, stop at a robot check) and a newer stable Morphe Desktop jar.
  Anything else it would have to download parks the pack. Signed-in screens are not tested for any pack
  upgrade: the owner tries new versions on the daily phone and problems are fixed when they report them. The same run
  also watches the two sources of the Amazon Shopping patches, which are part of the Lynx bundle and not a pack
  (`python tools/port_watch.py check`, section F of `packs/PROCESS.md`). Owner decision 2026-12-24 ("Yes, watch
  them"): each run also reports when Google Play has a newer version of Piano Tiles 2, Magic Tiles 3, Kpop Piano
  Beats or Music Piano 7 than our patches list (`python tools/app_watch.py check`, section E rule 7), and does
  nothing else about it. A run never merges Lynx's own upstream (Loki Patches).

## Branches, commits, releases

- Everything lands on `main` (upstream's design: a push to `main` is a release). Commit and
  `git push origin main` at every milestone.
- `chore:` no release, `fix:` patch release, `feat:` minor release. Releases are made only by
  `.github/workflows/release.yml`; never create or upload one by hand. Never hand-edit the
  generated files listed above.
- Ask the owner before pushing the first `feat:`/`fix:` that would publish a release.

## Build

Needs JDK 21 and the Android SDK (platform 36), and a GitHub token with `read:packages`.
In Git Bash from the repo root:

```bash
export JAVA_HOME="C:/Users/thoma/.jdks/temurin-21.0.13" ANDROID_HOME="C:/Users/thoma/Android/Sdk"
export GITHUB_ACTOR=xhyxfxxc GITHUB_TOKEN="$(gh auth token)"
./gradlew :patches:buildAndroid   # output: patches/build/libs/patches-*.mpp
./gradlew :extensions:extension:test   # the extension's unit tests (plain JVM tests)
python tools/audit.py             # the same audit CI runs before a release
```

Before a local bundle is compared with a release asset (`python -I tools/zipcmp.py`), build it with
`--rerun-tasks --no-build-cache`: a plain build can carry stale output folders. A full rebuild on this PC
and the CI build of the same commit have byte-identical code (checked for v3.8.0 on 2026-11-23).

Apply with Morphe Desktop, check fingerprints with `--validate`. Original APKs live in
`C:\Users\thoma\Morpheapp\apks\` (outside the repo); never commit APKs.

Tests (owner rule 2026-11-28): every change removes the tests it makes redundant and adds the tests it needs; a
failing or skipped test is reported or fixed, not deleted. For packs see `packs/PROCESS.md` B9.
