/*
 * Copyright (C) 2026 xhyxfxxc
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

package app.pianogames.patches.rewarded

import app.morphe.patcher.Fingerprint

// The ironSource LevelPlay Unity bridge is an unobfuscated package that Unity calls by name.
// It has two rewarded video APIs and all three apps contain both: the new RewardedAd class, and
// the legacy rewarded video methods of AndroidBridge (Magic Tiles 3 can switch between them by a
// remote flag).

private const val BRIDGE = "Lcom/ironsource/unity/androidbridge"
private const val REWARDED_AD = "$BRIDGE/RewardedAd;"
private const val ANDROID_BRIDGE = "$BRIDGE/AndroidBridge;"
private const val REWARDED_WRAPPER = "$BRIDGE/LevelPlayRewardedVideoWrapper;"

private const val UNITY_REWARDED_AD_LISTENER = "$BRIDGE/IUnityRewardedAdListener;"
private const val LEGACY_LISTENER = "$BRIDGE/UnityLevelPlayRewardedVideoListener;"
private const val LEGACY_MANUAL_LISTENER = "$BRIDGE/UnityLevelPlayRewardedVideoManualListener;"

private const val IRON_SOURCE_ERROR = "Lcom/ironsource/mediationsdk/logger/IronSourceError;"
private const val AD_INFO = "Lcom/ironsource/mediationsdk/adunit/adapter/utility/AdInfo;"

// New API: RewardedAd.

internal object RewardedAdSetupListenerFingerprint : Fingerprint(
    definingClass = REWARDED_AD,
    name = "setupRewardedListener",
    returnType = "V",
    parameters = listOf(UNITY_REWARDED_AD_LISTENER)
)

internal object RewardedAdIsAdReadyFingerprint : Fingerprint(
    definingClass = REWARDED_AD,
    name = "isAdReady",
    returnType = "Z",
    parameters = listOf()
)

internal object RewardedAdLoadAdFingerprint : Fingerprint(
    definingClass = REWARDED_AD,
    name = "loadAd",
    returnType = "V",
    parameters = listOf()
)

internal object RewardedAdShowAdFingerprint : Fingerprint(
    definingClass = REWARDED_AD,
    name = "showAd",
    returnType = "V",
    parameters = listOf("Ljava/lang/String;")
)

// Legacy API: AndroidBridge.

internal object BridgeSetRewardedVideoListenerFingerprint : Fingerprint(
    definingClass = ANDROID_BRIDGE,
    name = "setUnityRewardedVideoLevelPlayListener",
    returnType = "V",
    parameters = listOf(LEGACY_LISTENER)
)

internal object BridgeSetRewardedVideoManualListenerFingerprint : Fingerprint(
    definingClass = ANDROID_BRIDGE,
    name = "setUnityRewardedVideoManualLevelPlayListener",
    returnType = "V",
    parameters = listOf(LEGACY_MANUAL_LISTENER)
)

internal object BridgeIsRewardedVideoAvailableFingerprint : Fingerprint(
    definingClass = ANDROID_BRIDGE,
    name = "isRewardedVideoAvailable",
    returnType = "Z",
    parameters = listOf()
)

internal object BridgeLoadRewardedVideoFingerprint : Fingerprint(
    definingClass = ANDROID_BRIDGE,
    name = "loadRewardedVideo",
    returnType = "V",
    parameters = listOf()
)

internal object BridgeShowRewardedVideoFingerprint : Fingerprint(
    definingClass = ANDROID_BRIDGE,
    name = "showRewardedVideo",
    returnType = "V",
    parameters = listOf()
)

internal object BridgeShowRewardedVideoPlacementFingerprint : Fingerprint(
    definingClass = ANDROID_BRIDGE,
    name = "showRewardedVideo",
    returnType = "V",
    parameters = listOf("Ljava/lang/String;")
)

// Legacy API: the bridge's adapter for the real SDK callbacks. A real "no fill" must never tell
// the game that no video is available.

internal object WrapperOnAdUnavailableFingerprint : Fingerprint(
    definingClass = REWARDED_WRAPPER,
    name = "onAdUnavailable",
    returnType = "V",
    parameters = listOf()
)

internal object WrapperOnAdLoadFailedFingerprint : Fingerprint(
    definingClass = REWARDED_WRAPPER,
    name = "onAdLoadFailed",
    returnType = "V",
    parameters = listOf(IRON_SOURCE_ERROR)
)

internal object WrapperOnAdShowFailedFingerprint : Fingerprint(
    definingClass = REWARDED_WRAPPER,
    name = "onAdShowFailed",
    returnType = "V",
    parameters = listOf(IRON_SOURCE_ERROR, AD_INFO)
)
