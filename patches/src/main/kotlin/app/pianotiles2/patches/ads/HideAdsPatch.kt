/*
 * Copyright (C) 2026 xhyxfxxc
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

package app.pianotiles2.patches.ads

import app.loki.patches.universal.addMenuFlag
import app.loki.patches.universal.menuPatch
import app.morphe.patcher.patch.bytecodePatch
import app.morphe.patcher.patch.resourcePatch
import app.morphe.patcher.util.returnEarly
import app.pianotiles2.patches.shared.Constants.COMPATIBILITY_PIANO_TILES_2

private val hideAdsFlag = resourcePatch {
    execute {
        document("AndroidManifest.xml").use { it.addMenuFlag("app.loki.menu.pianotiles2ads") }
    }
}

/**
 * Interstitials are reported as never ready, so the game's own "no ad ready" path answers the native game
 * asynchronously on the GL thread. The show method itself is left untouched on purpose: answering from inside it
 * synchronously can leave the game stuck on its result screen. The requests that would load an interstitial are
 * stubbed, so nothing is fetched.
 */
@Suppress("unused")
val pianoTiles2HideAdsPatch = bytecodePatch(
    name = "Hide ads (Piano Tiles 2)",
    description = "Hides interstitial ads. Rewarded ads are handled by \"Skip rewarded ads (Piano Tiles 2)\".",
    default = true,
) {
    compatibleWith(COMPATIBILITY_PIANO_TILES_2)
    dependsOn(menuPatch, hideAdsFlag)

    execute {
        HasInterstitialFingerprint.method.returnEarly(false)
        GoogleHasInterstitialFingerprint.method.returnEarly(false)
        MaxInterstitialIsReadyFingerprint.method.returnEarly(false)

        RequestInterstitialFingerprint.method.returnEarly()
        ApplovinRequestAdFingerprint.method.returnEarly()
        GoogleRequestInterstitialFingerprint.method.returnEarly()
    }
}
