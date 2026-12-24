/*
 * Copyright (C) 2026 xhyxfxxc
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

package app.pianogames.extension;

import app.loki.extension.LokiLog;

import org.json.JSONObject;

import java.lang.reflect.Field;
import java.lang.reflect.InvocationTargetException;
import java.lang.reflect.Method;
import java.util.Collections;
import java.util.HashSet;
import java.util.Map;
import java.util.Set;
import java.util.UUID;
import java.util.WeakHashMap;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.Executors;
import java.util.concurrent.ScheduledExecutorService;
import java.util.concurrent.ThreadFactory;
import java.util.concurrent.TimeUnit;

/**
 * The Skip rewarded ads patch for Kpop Piano Beats, Music Piano 7 and Magic Tiles 3.
 * Answers rewarded video requests of the ironSource LevelPlay Unity bridge without showing an ad.
 * <p>
 * Two bridge APIs exist and both are handled: the new {@code RewardedAd} class with an
 * {@code IUnityRewardedAdListener}, and the legacy {@code AndroidBridge} rewarded video methods with
 * {@code UnityLevelPlayRewardedVideoListener} and {@code UnityLevelPlayRewardedVideoManualListener}.
 * The listeners are captured when the game registers them. A load then reports "ready" and a show
 * reports opened, rewarded and closed, as the real SDK would.
 * <p>
 * Every callback runs on one shared daemon thread, never on the caller's thread and never
 * synchronously inside the patched method. App classes are reached by reflection only.
 * Nothing in here may throw into the app.
 */
@SuppressWarnings("unused")
public final class PianoGamesRewards {

    private static final String BRIDGE_PACKAGE = "com.ironsource.unity.androidbridge.";
    private static final String NEW_LISTENER = BRIDGE_PACKAGE + "IUnityRewardedAdListener";
    private static final String LEGACY_LISTENER = BRIDGE_PACKAGE + "UnityLevelPlayRewardedVideoListener";
    private static final String LEGACY_MANUAL_LISTENER =
            BRIDGE_PACKAGE + "UnityLevelPlayRewardedVideoManualListener";

    private static final String REWARD_NAME = "Virtual Item";
    private static final int REWARD_AMOUNT = 1;
    private static final String DEFAULT_PLACEMENT = "DefaultRewardedVideo";

    // Delays, in milliseconds. Within one show the order is displayed, rewarded, closed.
    private static final long LOAD_DELAY = 200;
    private static final long LEGACY_INITIAL_AVAILABLE_DELAY = 1000;
    private static final long OPENED_DELAY = 150;
    private static final long REWARDED_DELAY = 500;
    private static final long CLOSED_DELAY = 850;
    private static final long LEGACY_AVAILABLE_AGAIN_DELAY = 1100;

    private static final Class<?>[] STRING = {String.class};
    private static final Class<?>[] TWO_STRINGS = {String.class, String.class};
    private static final Class<?>[] TWO_STRINGS_AND_INT = {String.class, String.class, int.class};

    /** New API: RewardedAd bridge object to its IUnityRewardedAdListener. */
    private static final Map<Object, Object> LISTENERS =
            Collections.synchronizedMap(new WeakHashMap<Object, Object>());

    /** Legacy API listeners. */
    private static volatile Object legacyListener;
    private static volatile Object legacyManualListener;

    private static final Map<String, Method> METHODS = new ConcurrentHashMap<String, Method>();

    private static final ScheduledExecutorService EXECUTOR =
            Executors.newSingleThreadScheduledExecutor(new ThreadFactory() {
                @Override
                public Thread newThread(Runnable runnable) {
                    Thread thread = new Thread(runnable, "xhyxfxxc-rewarded");
                    thread.setDaemon(true);
                    return thread;
                }
            });

    /** The failures already logged: one line each is enough for a report. Guarded by the class lock. */
    private static final Set<String> noted = new HashSet<String>();

    private PianoGamesRewards() {
    }

    // region New API (RewardedAd)

    /** Called at the start of RewardedAd.setupRewardedListener. */
    public static void setListener(Object rewardedAd, Object listener) {
        try {
            if (rewardedAd == null) return;
            if (listener == null) {
                LISTENERS.remove(rewardedAd);
            } else {
                LISTENERS.put(rewardedAd, listener);
            }
        } catch (Throwable t) {
            note("setListener failed", t);
        }
    }

    /** Replaces RewardedAd.loadAd: reports the ad as loaded. */
    public static void loadAd(final Object rewardedAd) {
        try {
            schedule(LOAD_DELAY, new Runnable() {
                @Override
                public void run() {
                    notifyNew(rewardedAd, "onAdLoaded", STRING, newAdInfo(rewardedAd, ""));
                }
            });
        } catch (Throwable t) {
            note("loadAd failed", t);
        }
    }

    /** Replaces RewardedAd.showAd: reports displayed, rewarded and closed. */
    public static void showAd(final Object rewardedAd, final String placementName) {
        try {
            final String placement = placementName == null ? "" : placementName;
            schedule(OPENED_DELAY, new Runnable() {
                @Override
                public void run() {
                    notifyNew(rewardedAd, "onAdDisplayed", STRING, newAdInfo(rewardedAd, placement));
                }
            });
            schedule(REWARDED_DELAY, new Runnable() {
                @Override
                public void run() {
                    notifyNew(rewardedAd, "onAdRewarded", TWO_STRINGS_AND_INT,
                            newAdInfo(rewardedAd, placement), REWARD_NAME, Integer.valueOf(REWARD_AMOUNT));
                }
            });
            schedule(CLOSED_DELAY, new Runnable() {
                @Override
                public void run() {
                    notifyNew(rewardedAd, "onAdClosed", STRING, newAdInfo(rewardedAd, placement));
                }
            });
            LokiLog.debug("Piano games: a rewarded ad was answered without playing");
        } catch (Throwable t) {
            note("showAd failed", t);
        }
    }

    private static void notifyNew(Object rewardedAd, String methodName, Class<?>[] types, Object... args) {
        try {
            Object listener = rewardedAd == null ? null : LISTENERS.get(rewardedAd);
            if (listener == null) {
                note("no listener for " + methodName + ", skipped", null);
                return;
            }
            invoke(listener, NEW_LISTENER, methodName, types, args);
        } catch (Throwable t) {
            note(methodName + " failed", t);
        }
    }

    /** The JSON the bridge's own LevelPlayUtils.adInfoToString emits. */
    private static String newAdInfo(Object rewardedAd, String placement) {
        String adUnitId = "";
        String adId = null;
        try {
            Object levelPlayAd = readRewardedAdField(rewardedAd);
            if (levelPlayAd != null) {
                String unitId = callStringGetter(levelPlayAd, "getAdUnitId");
                if (unitId != null) adUnitId = unitId;
                adId = callStringGetter(levelPlayAd, "getAdId");
            }
        } catch (Throwable ignored) {
            // Falls back to the defaults below.
        }
        if (adId == null) adId = UUID.randomUUID().toString();

        try {
            JSONObject json = new JSONObject();
            json.put("adId", adId);
            json.put("adUnitId", adUnitId);
            json.put("adUnitName", "");
            json.put("adFormat", "REWARDED");
            json.put("placementName", placement == null ? "" : placement);
            json.put("auctionId", "");
            json.put("country", "");
            json.put("ab", "");
            json.put("segmentName", "");
            json.put("adNetwork", "");
            json.put("instanceName", "");
            json.put("instanceId", "");
            json.put("revenue", 0.0d);
            json.put("precision", "");
            json.put("encryptedCPM", "");
            return json.toString();
        } catch (Throwable t) {
            note("cannot build ad info", t);
            return "{}";
        }
    }

    /** Reads the package-private field RewardedAd.mRewardedAd (the LevelPlayRewardedAd). */
    private static Object readRewardedAdField(Object rewardedAd) {
        try {
            if (rewardedAd == null) return null;
            for (Class<?> c = rewardedAd.getClass(); c != null; c = c.getSuperclass()) {
                try {
                    Field field = c.getDeclaredField("mRewardedAd");
                    field.setAccessible(true);
                    return field.get(rewardedAd);
                } catch (NoSuchFieldException ignored) {
                    // Try the superclass.
                }
            }
        } catch (Throwable ignored) {
            // Falls back to the defaults.
        }
        return null;
    }

    private static String callStringGetter(Object target, String methodName) {
        try {
            Object value = target.getClass().getMethod(methodName).invoke(target);
            return value instanceof String ? (String) value : null;
        } catch (Throwable ignored) {
            return null;
        }
    }

    // endregion

    // region Legacy API (AndroidBridge)

    /** Called at the start of AndroidBridge.setUnityRewardedVideoLevelPlayListener. */
    public static void setLegacyListener(Object listener) {
        try {
            legacyListener = listener;
            if (listener != null) {
                schedule(LEGACY_INITIAL_AVAILABLE_DELAY, legacyAvailable(listener));
            }
        } catch (Throwable t) {
            note("setLegacyListener failed", t);
        }
    }

    /** Called at the start of AndroidBridge.setUnityRewardedVideoManualLevelPlayListener. */
    public static void setLegacyManualListener(Object listener) {
        try {
            legacyManualListener = listener;
        } catch (Throwable t) {
            note("setLegacyManualListener failed", t);
        }
    }

    /** Replaces AndroidBridge.loadRewardedVideo. */
    public static void loadLegacy() {
        try {
            final Object manual = legacyManualListener;
            final Object regular = legacyListener;
            schedule(LOAD_DELAY, new Runnable() {
                @Override
                public void run() {
                    if (manual != null) {
                        notifyLegacy(manual, LEGACY_MANUAL_LISTENER, "onAdReady", STRING, legacyAdInfo());
                    }
                    if (regular != null) {
                        notifyLegacy(regular, LEGACY_LISTENER, "onAdAvailable", STRING, legacyAdInfo());
                    }
                }
            });
        } catch (Throwable t) {
            note("loadLegacy failed", t);
        }
    }

    /** Replaces AndroidBridge.showRewardedVideo(). */
    public static void showLegacy() {
        showLegacy(null);
    }

    /** Replaces AndroidBridge.showRewardedVideo(String). */
    public static void showLegacy(final String placementName) {
        try {
            final Object listener = legacyListener;
            if (listener == null) {
                note("no rewarded video listener, show skipped", null);
                return;
            }
            schedule(OPENED_DELAY, new Runnable() {
                @Override
                public void run() {
                    notifyLegacy(listener, LEGACY_LISTENER, "onAdOpened", STRING, legacyAdInfo());
                }
            });
            schedule(REWARDED_DELAY, new Runnable() {
                @Override
                public void run() {
                    notifyLegacy(listener, LEGACY_LISTENER, "onAdRewarded", TWO_STRINGS,
                            placementJson(placementName), legacyAdInfo());
                }
            });
            schedule(CLOSED_DELAY, new Runnable() {
                @Override
                public void run() {
                    notifyLegacy(listener, LEGACY_LISTENER, "onAdClosed", STRING, legacyAdInfo());
                }
            });
            schedule(LEGACY_AVAILABLE_AGAIN_DELAY, legacyAvailable(listener));
            LokiLog.debug("Piano games: a rewarded video was answered without playing");
        } catch (Throwable t) {
            note("showLegacy failed", t);
        }
    }

    private static Runnable legacyAvailable(final Object listener) {
        return new Runnable() {
            @Override
            public void run() {
                notifyLegacy(listener, LEGACY_LISTENER, "onAdAvailable", STRING, legacyAdInfo());
            }
        };
    }

    private static void notifyLegacy(Object listener, String interfaceName, String methodName,
                                     Class<?>[] types, Object... args) {
        try {
            invoke(listener, interfaceName, methodName, types, args);
        } catch (Throwable t) {
            note(methodName + " failed", t);
        }
    }

    /** The JSON the SDK's AdInfo.toString() emits. */
    private static String legacyAdInfo() {
        try {
            JSONObject json = new JSONObject();
            json.put("auctionId", "");
            json.put("adUnit", "rewarded_video");
            json.put("country", "");
            json.put("ab", "");
            json.put("segmentName", "");
            json.put("adNetwork", "");
            json.put("instanceName", "");
            json.put("instanceId", "");
            json.put("revenue", 0.0d);
            json.put("precision", "");
            json.put("lifetimeRevenue", 0.0d);
            json.put("encryptedCPM", "");
            return json.toString();
        } catch (Throwable t) {
            note("cannot build ad info", t);
            return "{}";
        }
    }

    /** The placement JSON. The bridge builds it from a HashMap of strings, so all values are strings. */
    private static String placementJson(String placementName) {
        try {
            JSONObject json = new JSONObject();
            json.put("placement_id", "0");
            json.put("placement_name",
                    placementName == null || placementName.length() == 0 ? DEFAULT_PLACEMENT : placementName);
            json.put("placement_reward_amount", String.valueOf(REWARD_AMOUNT));
            json.put("placement_reward_name", REWARD_NAME);
            return json.toString();
        } catch (Throwable t) {
            note("cannot build placement", t);
            return "{}";
        }
    }

    // endregion

    // region Shared helpers

    /** Runs the task on the shared executor thread after the delay. */
    private static void schedule(long delayMillis, Runnable task) {
        EXECUTOR.schedule(task, delayMillis, TimeUnit.MILLISECONDS);
    }

    /**
     * Calls an interface method of a listener by reflection. The method is resolved from the
     * interface class, which may be package-private, so it is made accessible first.
     */
    private static void invoke(Object listener, String interfaceName, String methodName,
                               Class<?>[] types, Object... args) throws Exception {
        Method method = resolve(interfaceName, methodName, types);
        if (method == null) return;
        try {
            method.invoke(listener, args);
        } catch (InvocationTargetException e) {
            Throwable cause = e.getCause() != null ? e.getCause() : e;
            note("listener " + methodName + " threw", cause);
        }
    }

    private static Method resolve(String interfaceName, String methodName, Class<?>[] types) {
        String key = interfaceName + "#" + methodName;
        Method method = METHODS.get(key);
        if (method != null) return method;
        try {
            Class<?> clazz = Class.forName(interfaceName, false, PianoGamesRewards.class.getClassLoader());
            method = clazz.getMethod(methodName, types);
            method.setAccessible(true);
            METHODS.put(key, method);
            return method;
        } catch (Throwable t) {
            note("cannot resolve " + key, t);
            return null;
        }
    }

    private static synchronized void note(String what, Throwable t) {
        if (!noted.add(what)) return;
        LokiLog.note("Piano games rewards failed: " + what + (t != null ? ": " + t : ""));
    }

    // endregion
}
