/*
 * Copyright (C) 2026 xhyxfxxc
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

package app.pianotiles2.patches.rewarded

import app.loki.patches.universal.addMenuFlag
import app.loki.patches.universal.menuPatch
import app.morphe.patcher.extensions.InstructionExtensions.addInstructions
import app.morphe.patcher.patch.bytecodePatch
import app.morphe.patcher.patch.resourcePatch
import app.morphe.patcher.util.returnEarly
import app.pianotiles2.patches.shared.Constants.COMPATIBILITY_PIANO_TILES_2
import app.pianotiles2.patches.shared.Constants.REWARDS

private val rewardsFlag = resourcePatch {
    execute {
        document("AndroidManifest.xml").use { it.addMenuFlag("app.loki.menu.pianotiles2rewards") }
    }
}

/**
 * Watch-a-video offers give their reward at once. The game always sees a rewarded video as ready; showing one calls
 * the extension (PianoTiles2Rewards), which reports a successful reward to the native game on the GL thread, never
 * synchronously from inside the game's own call. Rewarded ads are never loaded.
 */
@Suppress("unused")
val pianoTiles2SkipRewardedAdsPatch = bytecodePatch(
    name = "Skip rewarded ads (Piano Tiles 2)",
    description = "Grants the reward of watch-a-video offers immediately, without loading or showing an ad.",
    default = true,
) {
    compatibleWith(COMPATIBILITY_PIANO_TILES_2)
    dependsOn(menuPatch, rewardsFlag)
    extendWith("extensions/extension.mpe")

    execute {
        HasRewardedVideoFingerprint.method.returnEarly(true)

        ShowRewardedVideoFingerprint.method.addInstructions(
            0,
            """
                invoke-static {}, $REWARDS->grantReward()V
                return-void
            """,
        )

        RequestRewardedVideoFingerprint.method.returnEarly()
        GoogleRequestRewardedVideoFingerprint.method.returnEarly()
        ApplovinRewardedRequestAdFingerprint.method.returnEarly()
    }
}
