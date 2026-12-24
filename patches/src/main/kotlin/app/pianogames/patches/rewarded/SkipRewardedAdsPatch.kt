/*
 * Copyright (C) 2026 xhyxfxxc
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

package app.pianogames.patches.rewarded

import app.loki.patches.universal.addMenuFlag
import app.loki.patches.universal.menuPatch
import app.morphe.patcher.extensions.InstructionExtensions.addInstructions
import app.morphe.patcher.patch.bytecodePatch
import app.morphe.patcher.patch.resourcePatch
import app.morphe.patcher.util.returnEarly
import app.pianogames.patches.shared.Constants.ALL_GAMES
import app.pianogames.patches.shared.Constants.REWARDS

private val rewardsFlag = resourcePatch {
    execute {
        document("AndroidManifest.xml").use { it.addMenuFlag("app.loki.menu.pianogamesrewards") }
    }
}

/**
 * Watch-a-video offers give their reward at once, without loading or showing an ad. The games use the ironSource
 * LevelPlay bridge: its two rewarded video APIs (the RewardedAd class and the legacy methods of AndroidBridge) are
 * both redirected to the extension (PianoGamesRewards), which tells the game the ad loaded, was shown, the reward was
 * earned and the ad was closed, on its own thread and in the order the real SDK would.
 */
@Suppress("unused")
val pianoGamesSkipRewardedAdsPatch = bytecodePatch(
    name = "Skip rewarded ads (piano games)",
    description = "Grants the reward of watch-a-video offers immediately, without loading or showing an ad.",
    default = true,
) {
    compatibleWith(*ALL_GAMES.toTypedArray())
    dependsOn(menuPatch, rewardsFlag)
    extendWith("extensions/extension.mpe")

    execute {
        // New bridge API (RewardedAd). The listener is captured when the game registers it
        // (Magic Tiles 3 does not keep it in a field). The extension then answers load and show
        // on its own thread, in the order the real SDK would: loaded, displayed, rewarded, closed.
        RewardedAdSetupListenerFingerprint.method.addInstructions(
            0,
            """
                invoke-static {p0, p1}, $REWARDS->setListener(Ljava/lang/Object;Ljava/lang/Object;)V
            """,
        )
        RewardedAdIsAdReadyFingerprint.method.returnEarly(true)
        RewardedAdLoadAdFingerprint.method.addInstructions(
            0,
            """
                invoke-static {p0}, $REWARDS->loadAd(Ljava/lang/Object;)V
                return-void
            """,
        )
        RewardedAdShowAdFingerprint.method.addInstructions(
            0,
            """
                invoke-static {p0, p1}, $REWARDS->showAd(Ljava/lang/Object;Ljava/lang/String;)V
                return-void
            """,
        )

        // Legacy bridge API (AndroidBridge), same idea.
        BridgeSetRewardedVideoListenerFingerprint.method.addInstructions(
            0,
            """
                invoke-static {p1}, $REWARDS->setLegacyListener(Ljava/lang/Object;)V
            """,
        )
        BridgeSetRewardedVideoManualListenerFingerprint.method.addInstructions(
            0,
            """
                invoke-static {p1}, $REWARDS->setLegacyManualListener(Ljava/lang/Object;)V
            """,
        )
        BridgeIsRewardedVideoAvailableFingerprint.method.returnEarly(true)
        BridgeLoadRewardedVideoFingerprint.method.addInstructions(
            0,
            """
                invoke-static {}, $REWARDS->loadLegacy()V
                return-void
            """,
        )
        BridgeShowRewardedVideoFingerprint.method.addInstructions(
            0,
            """
                invoke-static {}, $REWARDS->showLegacy()V
                return-void
            """,
        )
        BridgeShowRewardedVideoPlacementFingerprint.method.addInstructions(
            0,
            """
                invoke-static {p1}, $REWARDS->showLegacy(Ljava/lang/String;)V
                return-void
            """,
        )

        // Real SDK callbacks of the legacy API are dropped, so a real "no fill" or show failure
        // can never tell the game that no video is available.
        WrapperOnAdUnavailableFingerprint.method.returnEarly()
        WrapperOnAdLoadFailedFingerprint.method.returnEarly()
        WrapperOnAdShowFailedFingerprint.method.returnEarly()
    }
}
