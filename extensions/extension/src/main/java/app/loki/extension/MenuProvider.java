/*
 * Copyright (C) 2026 Lokesh Sparrow
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

package app.loki.extension;

import android.content.ContentProvider;
import android.content.ContentValues;
import android.database.Cursor;
import android.net.Uri;
import android.os.Build;

/**
 * Starts with the app and puts "Lynx Patches" on the launcher's long-press menu. Declared by the menu patch;
 * the extension itself ships no manifest entries.
 */
public final class MenuProvider extends ContentProvider {
    @Override
    public boolean onCreate() {
        LokiLog.attach(getContext());
        // Written on purpose at every start: a report that arrives empty cannot be diagnosed, and this line alone
        // says whether the patched code ran at all.
        // audit: keep
        /* audit: keep */ LokiLog.note("loki: extension started in " + (getContext() == null ? "?" : getContext().getPackageName())
                + " (SDK " + Build.VERSION.SDK_INT + ")");
        // Wrap the app's crash handler as early as possible; the second call below catches handlers installed later.
        LokiLog.recordCrashes();
        // Splitwise's AMOLED switch layers its theme overlay onto every screen; registered before any activity.
        LokiSwitches.installAmoled(getContext());
        LokiSwitches.installMaterialYou(getContext());
        // The menu takes the app's own light or dark, read from the app's screens as they open.
        HostTheme.install(getContext());
        // The launcher shortcut is added beside the app's own and put back when the app replaces them.
        LokiShortcut.start(getContext());
        // The app's own crash SDKs install their handler after this provider starts; wrap theirs too.
        new android.os.Handler(android.os.Looper.getMainLooper()).postDelayed(LokiLog::recordCrashes, 8000);
        return true;
    }

    @Override public Cursor query(Uri uri, String[] p, String s, String[] a, String o) { return null; }
    @Override public String getType(Uri uri) { return null; }
    @Override public Uri insert(Uri uri, ContentValues v) { return null; }
    @Override public int delete(Uri uri, String s, String[] a) { return 0; }
    @Override public int update(Uri uri, ContentValues v, String s, String[] a) { return 0; }
}
