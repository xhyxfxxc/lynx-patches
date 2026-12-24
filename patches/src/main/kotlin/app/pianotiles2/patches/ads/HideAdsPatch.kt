/*
 * Copyright (C) 2026 xhyxfxxc
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

package app.pianotiles2.patches.ads

import app.loki.patches.universal.addMenuFlag
import app.loki.patches.universal.menuPatch
import app.morphe.patcher.extensions.InstructionExtensions.addInstructions
import app.morphe.patcher.patch.PatchException
import app.morphe.patcher.patch.bytecodePatch
import app.morphe.patcher.patch.resourcePatch
import app.morphe.patcher.util.returnEarly
import app.pianotiles2.patches.shared.Constants.COMPATIBILITY_PIANO_TILES_2
import app.pianotiles2.patches.shared.Constants.REWARDS

private val hideAdsFlag = resourcePatch {
    execute {
        document("AndroidManifest.xml").use { it.addMenuFlag("app.loki.menu.pianotiles2ads") }
    }
}

/**
 * Interstitials are reported as never ready, so the game's own "no ad ready" path answers the native game
 * asynchronously on the GL thread. The requests that would load an interstitial are stubbed, so nothing is fetched.
 * The AppLovin and Google show methods are left untouched on purpose: answering from inside them synchronously can
 * leave the game stuck on its result screen.
 *
 * 1.13.5 mediates through AppLovin MAX and 1.13.8 through Unity LevelPlay, and the patch takes whichever is there.
 * LevelPlay's show method answers nothing when no ad is ready, unlike the other two mediators, so there the patch
 * reports a hidden ad itself, posted to the GL thread (PianoTiles2Rewards.skipInterstitial).
 */
@Suppress("unused")
val pianoTiles2HideAdsPatch = bytecodePatch(
    name = "Hide ads (Piano Tiles 2)",
    description = "Hides interstitial ads. Rewarded ads are handled by \"Skip rewarded ads (Piano Tiles 2)\".",
    default = true,
) {
    compatibleWith(COMPATIBILITY_PIANO_TILES_2)
    dependsOn(menuPatch, hideAdsFlag)
    extendWith("extensions/extension.mpe")

    execute {
        HasInterstitialFingerprint.method.returnEarly(false)
        GoogleHasInterstitialFingerprint.method.returnEarly(false)
        MaxInterstitialIsReadyFingerprint.method.returnEarly(false)

        RequestInterstitialFingerprint.method.returnEarly()
        GoogleRequestInterstitialFingerprint.method.returnEarly()

        val applovin = ApplovinRequestAdFingerprint.methodOrNull
        val levelPlay = LevelPlayInterstitialLoadFingerprint.methodOrNull
        // Neither means a mediator this patch does not know: fail instead of leaving its ads on.
        if (applovin == null && levelPlay == null) {
            throw PatchException("Piano Tiles 2: no AppLovin or LevelPlay interstitial loader was found")
        }
        applovin?.returnEarly()
        if (levelPlay != null) {
            levelPlay.returnEarly()
            LevelPlayInterstitialIsAdReadyFingerprint.method.returnEarly(false)
            LevelPlayShowInterstitialFingerprint.method.addInstructions(
                0,
                """
                    invoke-static {}, $REWARDS->skipInterstitial()V
                    return-void
                """,
            )
        }
    }
}
