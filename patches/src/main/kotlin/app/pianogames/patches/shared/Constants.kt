/*
 * Copyright (C) 2026 xhyxfxxc
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

package app.pianogames.patches.shared

import app.morphe.patcher.patch.*

/**
 * Three Unity piano games that call their ad SDKs through the same two bridge libraries (ironSource LevelPlay and
 * Google Mobile Ads), so one set of patches serves all of them. The package is named `app.pianogames` for that reason.
 *
 * Each game lists the versions the patches were checked against (at most the newest two), plus "any other version"
 * as experimental. Each Compatibility is spelled out with its package name in full so tools/audit.py can read it.
 */
object Constants {
    /** Smali type of the runtime helper that answers rewarded videos without showing them (extensions/extension). */
    const val REWARDS = "Lapp/pianogames/extension/PianoGamesRewards;"

    /* The Google Play releases are split bundles (base APK plus splits), so every game is declared as XAPK. */

    val COMPATIBILITY_KPOP_PIANO_BEATS = Compatibility(
        name = "Kpop Piano Beats",
        packageName = "com.ningningstudio.kpopmagictiles",
        apkFileType = ApkFileType.XAPK,
        appIconColor = 0xEC407A,
        targets = listOf(
            AppTarget(version = "5.10.0"),
            AppTarget(version = null, isExperimental = true),
        ),
    )

    val COMPATIBILITY_MUSIC_PIANO_7 = Compatibility(
        name = "Music Piano 7",
        packageName = "com.bunbunstudio.magicblocktiles",
        apkFileType = ApkFileType.XAPK,
        appIconColor = 0x5C6BC0,
        targets = listOf(
            AppTarget(version = "3.10.0"),
            AppTarget(version = null, isExperimental = true),
        ),
    )

    val COMPATIBILITY_MAGIC_TILES_3 = Compatibility(
        name = "Magic Tiles 3",
        packageName = "com.youmusic.magictiles",
        apkFileType = ApkFileType.XAPK,
        appIconColor = 0xAB47BC,
        targets = listOf(
            AppTarget(version = "13.106.102"),
            AppTarget(version = "13.122.005"),
            AppTarget(version = null, isExperimental = true),
        ),
    )

    /** Every game the piano games patches support. */
    val ALL_GAMES = listOf(COMPATIBILITY_KPOP_PIANO_BEATS, COMPATIBILITY_MUSIC_PIANO_7, COMPATIBILITY_MAGIC_TILES_3)
}
