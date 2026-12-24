/*
 * Copyright (C) 2026 xhyxfxxc
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

package app.pianotiles2.patches.rewarded

import app.morphe.patcher.Fingerprint

// The game's native code calls these Java ad facade methods by name, so none of them are obfuscated.

internal object HasRewardedVideoFingerprint : Fingerprint(
    definingClass = "Lcom/kooapps/shared/ads/KaAdsManager;",
    name = "hasRewardedVideo",
    returnType = "Z",
    parameters = listOf()
)

internal object ShowRewardedVideoFingerprint : Fingerprint(
    definingClass = "Lcom/kooapps/shared/ads/KaAdsManager;",
    name = "showRewardedVideo",
    returnType = "V",
    parameters = listOf(
        "Ljava/lang/String;", "I", "I", "I",
        "Ljava/lang/String;", "Ljava/lang/String;", "Ljava/lang/String;"
    )
)

internal object RequestRewardedVideoFingerprint : Fingerprint(
    definingClass = "Lcom/kooapps/shared/ads/KaAdsManager;",
    name = "requestRewardedVideo",
    returnType = "V",
    parameters = listOf()
)

internal object GoogleRequestRewardedVideoFingerprint : Fingerprint(
    definingClass = "Lcom/kooapps/shared/ads/GoogleAdManager;",
    name = "RequestRewardedVideo",
    returnType = "V",
    parameters = listOf()
)

internal object ApplovinRewardedRequestAdFingerprint : Fingerprint(
    definingClass = "Lcom/kooapps/shared/ads/ApplovinRewardedHandler;",
    name = "requestAd",
    returnType = "V",
    parameters = listOf()
)

// 1.13.8 mediates through Unity LevelPlay where 1.13.5 used AppLovin MAX (see the ads fingerprints).
internal object LevelPlayRewardedLoadFingerprint : Fingerprint(
    definingClass = "Lcom/kooapps/shared/ads/levelplay/LevelPlayRewardedSlot;",
    name = "loadWithBidFloorCpm",
    returnType = "V",
    parameters = listOf("D")
)
