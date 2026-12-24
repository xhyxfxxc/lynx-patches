/*
 * Copyright (C) 2026 xhyxfxxc
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

package app.pianotiles2.extension;

import app.loki.extension.LokiLog;

import java.lang.reflect.InvocationTargetException;
import java.lang.reflect.Method;
import java.util.HashSet;
import java.util.Set;

/**
 * The runtime helper of the Piano Tiles 2 patches. It answers the native game where an ad would have played: a
 * watch-a-video offer gets its reward, and on the LevelPlay mediator an interstitial is reported hidden.
 *
 * The game learns both results only through KaAdsUtil.nativeOnAdHidden(boolean). The game's own code always delivers
 * that call asynchronously on the GL thread, so it is posted here the same way. It must never be called synchronously
 * from inside the game's own call into Java.
 *
 * App classes are reached by reflection only. Nothing in here may throw into the app.
 */
@SuppressWarnings("unused")
public final class PianoTiles2Rewards {
    private static final String ADS_UTIL_CLASS = "com.kooapps.shared.ads.KaAdsUtil";
    private static final String ENGINE_CLASS = "dev.axmol.lib.AxmolEngine";

    private static volatile Method nativeOnAdHidden;
    private static volatile Method runOnGLThread;

    /** The failures already logged: one line each is enough for a report. Guarded by the class lock. */
    private static final Set<String> noted = new HashSet<String>();

    private PianoTiles2Rewards() {
    }

    /**
     * Called instead of the game's own "show rewarded video" method. Reports a successful reward to the native game,
     * asynchronously on the GL thread.
     */
    public static void grantReward() {
        reportHidden("a rewarded video");
    }

    /**
     * Called instead of LevelPlay's "show interstitial" method (1.13.8). That method tells the native game nothing when
     * no ad is ready, while the game's other two mediators report a hidden ad, so this reports the same.
     */
    public static void skipInterstitial() {
        reportHidden("an interstitial");
    }

    private static void reportHidden(final String ad) {
        try {
            final Method hidden = getNativeOnAdHidden();
            final Method post = getRunOnGLThread();
            if (hidden == null || post == null) {
                // Do not fall back to a synchronous call, it can leave the game stuck.
                note("cannot post the answer to the GL thread, doing nothing", null);
                return;
            }

            post.invoke(null, new Runnable() {
                @Override
                public void run() {
                    try {
                        hidden.invoke(null, Boolean.TRUE);
                        LokiLog.debug("Piano Tiles 2: " + ad + " was answered without playing");
                    } catch (Throwable t) {
                        note("nativeOnAdHidden failed", t);
                    }
                }
            });
        } catch (Throwable t) {
            note("answering " + ad + " failed", t);
        }
    }

    private static Method getNativeOnAdHidden() {
        Method method = nativeOnAdHidden;
        if (method == null) {
            method = resolve(ADS_UTIL_CLASS, "nativeOnAdHidden", boolean.class);
            nativeOnAdHidden = method;
        }
        return method;
    }

    private static Method getRunOnGLThread() {
        Method method = runOnGLThread;
        if (method == null) {
            method = resolve(ENGINE_CLASS, "runOnGLThread", Runnable.class);
            runOnGLThread = method;
        }
        return method;
    }

    /** Resolves a static app method. Returns null, after logging, when it does not exist. */
    private static Method resolve(String className, String methodName, Class<?>... parameterTypes) {
        try {
            Class<?> clazz = Class.forName(className, true, PianoTiles2Rewards.class.getClassLoader());
            Method method;
            try {
                method = clazz.getMethod(methodName, parameterTypes);
            } catch (NoSuchMethodException e) {
                method = clazz.getDeclaredMethod(methodName, parameterTypes);
            }
            method.setAccessible(true);
            return method;
        } catch (Throwable t) {
            note("cannot resolve " + className + "." + methodName, t);
            return null;
        }
    }

    private static synchronized void note(String what, Throwable t) {
        if (!noted.add(what)) return;
        Throwable cause = t instanceof InvocationTargetException && t.getCause() != null ? t.getCause() : t;
        LokiLog.note("Piano Tiles 2 ads failed: " + what + (cause != null ? ": " + cause : ""));
    }
}
