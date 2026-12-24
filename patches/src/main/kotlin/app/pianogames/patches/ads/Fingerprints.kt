/*
 * Copyright (C) 2026 xhyxfxxc
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

package app.pianogames.patches.ads

import app.morphe.patcher.Fingerprint

// The Unity games call their ad SDKs only through two bridge libraries (ironSource LevelPlay
// and Google Mobile Ads). Unity calls these classes and methods by name, so none of them
// are obfuscated.

private const val IRONSOURCE_BRIDGE = "Lcom/ironsource/unity/androidbridge"
private const val GOOGLE_UNITY_ADS = "Lcom/google/unity/ads"
private const val AD_REQUEST = "Lcom/google/android/gms/ads/AdRequest;"
private const val PRELOAD_CONFIGURATION = "Lcom/google/android/gms/ads/preload/PreloadConfiguration;"

// Mandatory in all three apps.

internal object IronSourceInterstitialLoadFingerprint : Fingerprint(
    definingClass = "$IRONSOURCE_BRIDGE/InterstitialAd;",
    name = "loadAd",
    returnType = "V",
    parameters = listOf()
)

internal object IronSourceBannerLoadFingerprint : Fingerprint(
    definingClass = "$IRONSOURCE_BRIDGE/BannerAd;",
    name = "load",
    returnType = "V",
    parameters = listOf()
)

internal object IronSourceBridgeLoadInterstitialFingerprint : Fingerprint(
    definingClass = "$IRONSOURCE_BRIDGE/AndroidBridge;",
    name = "loadInterstitial",
    returnType = "V",
    parameters = listOf()
)

internal object IronSourceBridgeLoadBannerFingerprint : Fingerprint(
    definingClass = "$IRONSOURCE_BRIDGE/AndroidBridge;",
    name = "loadBanner",
    returnType = "V",
    parameters = listOf(
        "Ljava/lang/String;", "I", "I", "I", "Ljava/lang/String;", "Z", "Z", "F", "F"
    )
)

internal object GoogleBannerLoadAdFingerprint : Fingerprint(
    definingClass = "$GOOGLE_UNITY_ADS/Banner;",
    name = "loadAd",
    returnType = "V",
    parameters = listOf(AD_REQUEST)
)

internal object GoogleInterstitialLoadAdFingerprint : Fingerprint(
    definingClass = "$GOOGLE_UNITY_ADS/Interstitial;",
    name = "loadAd",
    returnType = "V",
    parameters = listOf("Ljava/lang/String;", AD_REQUEST)
)

internal object GoogleAppOpenLoadAdFingerprint : Fingerprint(
    definingClass = "$GOOGLE_UNITY_ADS/UnityAppOpenAd;",
    name = "loadAd",
    returnType = "V",
    parameters = listOf("Ljava/lang/String;", AD_REQUEST)
)

internal object GoogleRewardedInterstitialLoadAdFingerprint : Fingerprint(
    definingClass = "$GOOGLE_UNITY_ADS/UnityRewardedInterstitialAd;",
    name = "loadAd",
    returnType = "V",
    parameters = listOf("Ljava/lang/String;", AD_REQUEST)
)

// Optional: present only in some of the apps.

/** Native ads. Present in Kpop Piano Beats and Music Piano 7. */
internal object GoogleNativeLoadAdFingerprint : Fingerprint(
    definingClass = "$GOOGLE_UNITY_ADS/UnityAdLoader;",
    name = "loadAd",
    returnType = "V",
    parameters = listOf(AD_REQUEST)
)

/** App open ad preloader. Present in Magic Tiles 3. */
internal object GoogleAppOpenPreloaderStartFingerprint : Fingerprint(
    definingClass = "$GOOGLE_UNITY_ADS/UnityAppOpenAdPreloader;",
    name = "start",
    returnType = "Z",
    parameters = listOf("Ljava/lang/String;", PRELOAD_CONFIGURATION)
)

/** Interstitial ad preloader. Present in Magic Tiles 3. */
internal object GoogleInterstitialPreloaderStartFingerprint : Fingerprint(
    definingClass = "$GOOGLE_UNITY_ADS/UnityInterstitialAdPreloader;",
    name = "start",
    returnType = "Z",
    parameters = listOf("Ljava/lang/String;", PRELOAD_CONFIGURATION)
)
