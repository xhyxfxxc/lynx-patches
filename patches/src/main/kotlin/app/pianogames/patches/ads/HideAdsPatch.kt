/*
 * Copyright (C) 2026 xhyxfxxc
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

package app.pianogames.patches.ads

import app.loki.patches.universal.addMenuFlag
import app.loki.patches.universal.menuPatch
import app.morphe.patcher.extensions.InstructionExtensions.addInstructions
import app.morphe.patcher.patch.bytecodePatch
import app.morphe.patcher.patch.resourcePatch
import app.morphe.patcher.util.returnEarly
import app.pianogames.patches.shared.Constants.ALL_GAMES

private val hideAdsFlag = resourcePatch {
    execute {
        document("AndroidManifest.xml").use { it.addMenuFlag("app.loki.menu.pianogamesads") }
    }
}

/**
 * The games load banner, interstitial, app open and native ads through the two bridge libraries, so the loads are
 * stopped there. Interstitial and app open loads go to the bridge's own pollAd(String) instead of returning: pollAd
 * asks for a preloaded ad, finds none, and then calls the game's normal "failed to load" callback, so the game is
 * told the load failed instead of waiting forever for a result.
 */
@Suppress("unused")
val pianoGamesHideAdsPatch = bytecodePatch(
    name = "Hide ads (piano games)",
    description = "Hides banner, interstitial, app open and native ads: they never load. " +
        "Rewarded ads are handled by \"Skip rewarded ads (piano games)\".",
    default = true,
) {
    compatibleWith(*ALL_GAMES.toTypedArray())
    dependsOn(menuPatch, hideAdsFlag)

    execute {
        // ironSource LevelPlay bridge: stop interstitial and banner loads.
        IronSourceInterstitialLoadFingerprint.method.returnEarly()
        IronSourceBannerLoadFingerprint.method.returnEarly()
        IronSourceBridgeLoadInterstitialFingerprint.method.returnEarly()
        IronSourceBridgeLoadBannerFingerprint.method.returnEarly()

        // Google Mobile Ads bridge.
        GoogleBannerLoadAdFingerprint.method.returnEarly()

        GoogleInterstitialLoadAdFingerprint.method.addInstructions(
            0,
            """
                invoke-virtual {p0, p1}, Lcom/google/unity/ads/Interstitial;->pollAd(Ljava/lang/String;)V
                return-void
            """,
        )
        GoogleAppOpenLoadAdFingerprint.method.addInstructions(
            0,
            """
                invoke-virtual {p0, p1}, Lcom/google/unity/ads/UnityAppOpenAd;->pollAd(Ljava/lang/String;)V
                return-void
            """,
        )

        GoogleRewardedInterstitialLoadAdFingerprint.method.returnEarly()

        // Optional classes: skipped when the game does not contain them.
        GoogleNativeLoadAdFingerprint.methodOrNull?.returnEarly()
        GoogleAppOpenPreloaderStartFingerprint.methodOrNull?.returnEarly(false)
        GoogleInterstitialPreloaderStartFingerprint.methodOrNull?.returnEarly(false)
    }
}
