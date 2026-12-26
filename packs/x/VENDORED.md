# Vendored source (Lynx build)

Two libraries by crimera are built from source that Lynx reviewed, instead of being downloaded as prebuilt
binaries from crimera's GitHub Packages. `settings.gradle.kts` includes them as sibling builds and fails if a
folder is missing, so no crimera binary and no token can be pulled.

| Folder | What | Upstream | Tag | Commit | Date taken |
| --- | --- | --- | --- | --- | --- |
| `piko-patches-library-lib/` | `app.crimera:piko-patches-library` (patch side) and `app.crimera:piko-extension-library` (code dexed into the app) | https://github.com/piko-org/piko-patches-library | v0.11.0-dev.2 (pre-release) | 344d8d39ea82382590a92bbfdfa6ad52eafb6863 | 2026-12-27 |
| `morphe-bytecode-lib/` | `crimera:morphe-bytecode` (typed Dalvik bytecode emission) | https://github.com/crimera/morphe-bytecode | v0.1.5 | bd967b6553e557e6940206f1d72f453387e55a31 | 2026-12-11 |

Why: built from reviewed source instead of crimera's prebuilt binaries. The source of both was read at these exact
tags and found SAFE (reviews in the Morpheapp work folder, `upstream-src\_audit\`: `piko-v3.12.0-review.md`,
section "Lynx decisions for 3.12.0-lynx.1", and `piko-v3.13.0-review.md` for the change to v0.11.0-dev.2).

What was left out of the copy: `.git/`, `.github/`, `gradle/wrapper/`, `gradlew`, `gradlew.bat`, `package.json`,
`package-lock.json`, `.releaserc` (release tooling for npm), any `build/` folder. Lynx changes to these files:
only `piko-patches-library-lib/settings.gradle.kts` (the `CrimeraPackages` repository block is removed, so the
library can only use the sibling `morphe-bytecode-lib`). Nothing else differs from the tag.

How to refresh: when upstream Piko names a newer version of either library in its build, fetch that tag's source
with git (a read, not a download of binaries), review it like any upstream code (read the whole diff against the
copy here, search for network and code-loading calls, check that the build files add no plugin or repository
beyond Maven Central, Google, the Gradle Plugin Portal, JitPack and MorpheApp's registry), then replace the
folder's files with that tag's source (same leave-outs), re-apply the settings change above, update the table in
this file, build with `--rerun-tasks --no-build-cache`, and note it in `LYNX.md`.
