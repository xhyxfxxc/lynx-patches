/*
 * Copyright (C) 2026 xhyxfxxc
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

package app.pianotiles2.patches.shared

import app.morphe.patcher.patch.*

/**
 * Piano Tiles 2 by Kooapps (package com.kooapps.pianotiles2gp). Its own ad facade keeps readable class and method
 * names, because the native game calls them by name.
 */
object Constants {
    const val PACKAGE = "com.kooapps.pianotiles2gp"

    /** Smali type of the runtime helper that answers the game where an ad would have played (extensions/extension). */
    const val REWARDS = "Lapp/pianotiles2/extension/PianoTiles2Rewards;"

    /** The Google Play release is a split bundle (base APK plus ABI and density splits), so it is declared as XAPK. */
    val COMPATIBILITY_PIANO_TILES_2 = Compatibility(
        name = "Piano Tiles 2",
        packageName = PACKAGE,
        apkFileType = ApkFileType.XAPK,
        appIconColor = 0x424242,
        targets = listOf(
            AppTarget(version = "1.13.5"),
            AppTarget(version = "1.13.8"),
            AppTarget(version = null, isExperimental = true),
        ),
    )
}
