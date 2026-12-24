/*
 * Copyright (C) 2026 xhyxfxxc
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

package app.pianotiles2.patches.ads

import app.morphe.patcher.Fingerprint

// The game's native code calls these Java ad facade methods by name, so none of them are obfuscated.

internal object HasInterstitialFingerprint : Fingerprint(
    definingClass = "Lcom/kooapps/shared/ads/KaAdsManager;",
    name = "hasInterstitial",
    returnType = "Z",
    parameters = listOf()
)

internal object RequestInterstitialFingerprint : Fingerprint(
    definingClass = "Lcom/kooapps/shared/ads/KaAdsManager;",
    name = "requestInterstitial",
    returnType = "V",
    parameters = listOf()
)

internal object GoogleHasInterstitialFingerprint : Fingerprint(
    definingClass = "Lcom/kooapps/shared/ads/GoogleAdManager;",
    name = "hasInterstitial",
    returnType = "Z",
    parameters = listOf()
)

internal object MaxInterstitialIsReadyFingerprint : Fingerprint(
    definingClass = "Lcom/applovin/mediation/ads/MaxInterstitialAd;",
    name = "isReady",
    returnType = "Z",
    parameters = listOf()
)

internal object ApplovinRequestAdFingerprint : Fingerprint(
    definingClass = "Lcom/kooapps/shared/ads/ApplovinInterstitialHandler;",
    name = "requestAd",
    returnType = "V",
    parameters = listOf()
)

internal object GoogleRequestInterstitialFingerprint : Fingerprint(
    definingClass = "Lcom/kooapps/shared/ads/GoogleAdManager;",
    name = "RequestInterstitial",
    returnType = "V",
    parameters = listOf()
)
