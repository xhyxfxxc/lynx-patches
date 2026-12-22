/*
 * Copyright (C) 2026 Lokesh Sparrow
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

package app.loki.extension;

import android.content.Context;
import android.content.pm.ApplicationInfo;
import android.content.pm.PackageManager;
import android.os.Bundle;

import java.util.ArrayList;
import java.util.List;

/** What the menu screen is allowed to know: brand, and which patches wrote a flag into the manifest. */
public final class MenuInfo {
    public static final String BRAND = "Lynx Patches";
    public static final String AUTHOR = "xhyxfxxc";
    public static final String GITHUB = "https://github.com/xhyxfxxc/lynx-patches";
    public static final String REPO = "xhyxfxxc/lynx-patches";

    private MenuInfo() {
    }

    /** Replaced at patch time with the bundle version. Left as "dev" if that step did not run. */
    public static String patchesVersion() {
        return "dev";
    }

    public static Bundle flags(Context context) {
        try {
            ApplicationInfo info = context.getPackageManager().getApplicationInfo(
                    context.getPackageName(), PackageManager.GET_META_DATA);
            return info.metaData != null ? info.metaData : new Bundle();
        } catch (Exception e) {
            return new Bundle();
        }
    }

    public static boolean on(Context context, String key) {
        return flags(context).getBoolean(key, false);
    }

    /**
     * The patches this bundle has for the app the screen is running in, with whether each was applied. The
     * flags are written into the manifest by the patches themselves, so this is what was really patched.
     * The package may carry the Change package name suffix, so it is matched by prefix.
     */
    public static String[][] patches(Context context) {
        Bundle flags = flags(context);
        String pkg = context.getPackageName();
        List<String[]> rows = new ArrayList<>();
        if (pkg.startsWith("com.Splitwise.SplitwiseMobile")) {
            rows.add(new String[]{"Enable premium features (Splitwise)", flag(flags, "app.loki.menu.premium")});
            rows.add(new String[]{"Hide Pro ads and upsells", flag(flags, "app.loki.menu.proads")});
            rows.add(new String[]{"AMOLED black (Splitwise)", flag(flags, "app.loki.menu.amoled")});
            rows.add(new String[]{"Material You (Splitwise)", flag(flags, "app.loki.menu.materialyou")});
            rows.add(new String[]{"GmsCore support (Splitwise)", flag(flags, "app.loki.menu.gmscore")});
        } else if (pkg.startsWith("com.truecaller")) {
            rows.add(new String[]{"Enable premium features (Truecaller)", flag(flags, "app.loki.menu.premium")});
            rows.add(new String[]{"Hide ads (Truecaller)", flag(flags, "app.loki.menu.hideads")});
            rows.add(new String[]{"Hide after-call screen", flag(flags, "app.loki.menu.aftercall")});
            rows.add(new String[]{"Anonymous profile viewing", flag(flags, "app.loki.menu.anonview")});
            rows.add(new String[]{"Anonymous search", flag(flags, "app.loki.menu.anonsearch")});
            rows.add(new String[]{"Hide bottom bar tabs (Truecaller)", flag(flags, "app.loki.menu.tctabs")});
            rows.add(new String[]{"Plain caller announcement (Truecaller)", flag(flags, "app.loki.menu.plainannounce")});
            rows.add(new String[]{"GmsCore support (Truecaller)", flag(flags, "app.loki.menu.gmscore")});
        } else if (pkg.startsWith("com.cricbuzz")) {
            rows.add(new String[]{"Hide ads (Cricbuzz)", flag(flags, "app.loki.menu.hideads")});
        } else if (pkg.startsWith("com.google.android.apps.photos")) {
            rows.add(new String[]{"Unlimited backup (Pixel XL)", flag(flags, "app.loki.menu.pixelspoof")});
            rows.add(new String[]{"Only real camera photos count as Camera", flag(flags, "app.loki.menu.dcimcamera")});
            rows.add(new String[]{"Backup doctor (Google Photos)", flag(flags, "app.loki.menu.backupdoctor")});
            rows.add(new String[]{"Storage audit (Google Photos)", flag(flags, "app.loki.menu.storageaudit")});
            rows.add(new String[]{"Clean shares (Google Photos)", flag(flags, "app.loki.menu.cleanshare")});
            rows.add(new String[]{"Removable storage (Google Photos)", flag(flags, "app.loki.menu.removable")});
            rows.add(new String[]{"GmsCore support (Google Photos)", flag(flags, "app.loki.menu.gmscore")});
        } else if (pkg.startsWith("com.amazon.mShop.android.shopping")) {
            rows.add(new String[]{"Remove ads", flag(flags, "app.loki.menu.amazonadblock")});
            rows.add(new String[]{"Price history card", flag(flags, "app.loki.menu.amazonprice")});
            rows.add(new String[]{"Dark mode", flag(flags, "app.loki.menu.amazondark")});
            rows.add(new String[]{"Disable video autoplay", flag(flags, "app.loki.menu.amazonautoplay")});
            rows.add(new String[]{"Disable search suggestions tracking", flag(flags, "app.loki.menu.amazonsuggest")});
            rows.add(new String[]{"Open links in browser", flag(flags, "app.loki.menu.amazonlinks")});
            rows.add(new String[]{"Hide Alexa for Shopping tab", flag(flags, "app.loki.menu.amazonalexa")});
            rows.add(new String[]{"Fix Amazon manifest conflicts", flag(flags, "app.loki.menu.amazonmanifest")});
        } else if (pkg.startsWith("kr.co.smartstudy.")) {
            // The Pinkfong games: only some of them have rewarded ads, so the second row reads "false" in the rest.
            rows.add(new String[]{"Hide ads (Pinkfong)", flag(flags, "app.loki.menu.pinkfongads")});
            rows.add(new String[]{"Skip rewarded ads (Pinkfong)", flag(flags, "app.loki.menu.pinkfongrewards")});
        } else if (pkg.startsWith("com.inverseai.video_converter")) {
            rows.add(new String[]{"Hide ads (Video Converter)", flag(flags, "app.loki.menu.hideads")});
            rows.add(new String[]{"Skip rewarded ads (Video Converter)", flag(flags, "app.loki.menu.videoconverterrewards")});
        } else if (pkg.startsWith("com.mxtech.videoplayer")) {
            rows.add(new String[]{"All codecs", flag(flags, "app.loki.menu.codec")});
            rows.add(new String[]{"Skip license check", flag(flags, "app.loki.menu.license")});
            rows.add(new String[]{"GmsCore support (MX Player Pro)", flag(flags, "app.loki.menu.gmscore")});
        } else if (pkg.startsWith("idm.internet.download.manager")) {
            rows.add(new String[]{"Remove ads (1DM)", flag(flags, "app.loki.menu.hideads")});
            rows.add(new String[]{"Remove 1DM+ promotions", flag(flags, "app.loki.menu.promos")});
            rows.add(new String[]{"Rename to IDM+", flag(flags, "app.loki.menu.rename")});
        } else if (pkg.startsWith("com.openai.chatgpt")) {
            rows.add(new String[]{"Hide ads (ChatGPT)", flag(flags, "app.loki.menu.hideads")});
            rows.add(new String[]{"Remove telemetry (ChatGPT)", flag(flags, "app.loki.menu.telemetry")});
            rows.add(new String[]{"Hide upgrade prompts (ChatGPT)", flag(flags, "app.loki.menu.promos")});
            rows.add(new String[]{"Hide follow-up suggestions (ChatGPT)", flag(flags, "app.loki.menu.followups")});
            rows.add(new String[]{"Temporary chats by default (ChatGPT)", flag(flags, "app.loki.menu.tempchat")});
            rows.add(new String[]{"Copy answers as plain text (ChatGPT)", flag(flags, "app.loki.menu.plaincopy")});
            rows.add(new String[]{"Open links in your browser (ChatGPT)", flag(flags, "app.loki.menu.extbrowser")});
            rows.add(new String[]{"Export chats as Markdown (ChatGPT)", flag(flags, "app.loki.menu.mdexport")});
            rows.add(new String[]{"GmsCore support (ChatGPT)", flag(flags, "app.loki.menu.gmscore")});
        } else if (pkg.startsWith("com.google.android.inputmethod.latin")) {
            rows.add(new String[]{"Pixel features (Gboard)", flag(flags, "app.loki.menu.gboardfeatures")});
            rows.add(new String[]{"Pixel look (Gboard)", flag(flags, "app.loki.menu.gboardlook")});
            rows.add(new String[]{"Clipboard history (Gboard)", flag(flags, "app.loki.menu.gboardclipboard")});
            rows.add(new String[]{"Incognito (Gboard)", flag(flags, "app.loki.menu.gboardincognito")});
            rows.add(new String[]{"Rambler auto-stop (Gboard)", flag(flags, "app.loki.menu.gboardramblerstop")});
            rows.add(new String[]{"Silent voice typing (Gboard)", flag(flags, "app.loki.menu.gboardsilent")});
            rows.add(new String[]{"Bluetooth microphone (Gboard)", flag(flags, "app.loki.menu.gboardbtmic")});
            rows.add(new String[]{"Signature check (Gboard)", flag(flags, "app.loki.menu.signature")});
            rows.add(new String[]{"Install next to the original (Gboard)", pkg.endsWith(".loki") ? "true" : "false"});
        } else if (pkg.startsWith("com.metalsoft.trackchecker_mobile")) {
            rows.add(new String[]{"Remove ads (TrackChecker)", flag(flags, "app.loki.menu.hideads")});
        } else if (pkg.startsWith("com.dv.adm")) {
            rows.add(new String[]{"Remove ads (ADM)", flag(flags, "app.loki.menu.hideads")});
        } else if (pkg.startsWith("com.imo.android.imoimhd")) {
            rows.add(new String[]{"Remove ads (IMO)", flag(flags, "app.loki.menu.hideads")});
            rows.add(new String[]{"Hide voice rooms tab (IMO)", flag(flags, "app.loki.menu.hidevoice")});
            rows.add(new String[]{"Hide emoji suggestions (IMO)", flag(flags, "app.loki.menu.hidesuggest")});
            rows.add(new String[]{"Spoof signature (IMO)", flag(flags, "app.loki.menu.sigspoof")});
            rows.add(new String[]{"Allow screenshots (IMO)", flag(flags, "app.loki.menu.screenshots")});
            rows.add(new String[]{"Allow story recording during calls (IMO)", flag(flags, "app.loki.menu.storycall")});
            rows.add(new String[]{"Allow sending apps (IMO)", flag(flags, "app.loki.menu.sendapk")});
            rows.add(new String[]{"Disappearing messages (IMO)", flag(flags, "app.loki.menu.burn")});
            rows.add(new String[]{"Hide Premium on Me page (IMO)", flag(flags, "app.loki.menu.hidepremium")});
        } else if (pkg.startsWith("com.cv.docscanner")) {
            rows.add(new String[]{"Enable premium features (Doc Scanner)", flag(flags, "app.loki.menu.premium")});
            rows.add(new String[]{"Hide ads (Doc Scanner)", flag(flags, "app.loki.menu.hideads")});
            rows.add(new String[]{"Declutter", flag(flags, "app.loki.menu.declutter")});
            rows.add(new String[]{"GmsCore support (Doc Scanner)", flag(flags, "app.loki.menu.gmscore")});
            rows.add(new String[]{"Allow clone", flag(flags, "app.loki.menu.allowclone")});
        }
        // The universal patches run on every app, so their rows are appended here instead of being retyped per
        // app - one copy means an app cannot quietly lose a row the others have.
        // "Remove ads and trackers" is one patch; advertising ID and analytics are its options, not patches of their own.
        boolean ads = "true".equals(flag(flags, "app.loki.menu.ads")) || "true".equals(flag(flags, "app.loki.menu.adid"))
                || "true".equals(flag(flags, "app.loki.menu.analytics"));
        rows.add(new String[]{"Remove ads and trackers", ads ? "true" : "false"});
        rows.add(new String[]{"Change package name", flag(flags, "app.loki.menu.clone")});
        return rows.toArray(new String[0][]);
    }

    private static String flag(Bundle flags, String key) {
        return flags.getBoolean(key, false) ? "true" : "false";
    }
}
