/*
 * Copyright (C) 2026 xhyxfxxc
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

package app.linkedin.extension;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertFalse;
import static org.junit.Assert.assertNull;
import static org.junit.Assert.assertTrue;

import org.junit.Test;

import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * Patch status. For the apps only Lynx patches (Amazon Shopping, the Pinkfong games, Video Converter, the piano
 * games): every patch the page lists has a one-line description, and the one patch with a switch of its own is wired
 * to that switch. A patch added to MenuInfo and not to PatchBlurbs and PatchSwitches would show "Applied" with no
 * description and a switch it cannot read. For every app: PatchBlurbs and PatchSwitches name only patches that
 * MenuInfo lists, so a description or a switch left behind by a patch that was removed (or brought back by an
 * upstream merge) shows up here.
 */
public class LynxPatchStatusTest {
    /** The patches of Lynx's own apps, as MenuInfo lists them (the names the Patch status cards carry). */
    private static final List<String> EXPECTED = Arrays.asList(
            "Remove ads",
            "Price history card",
            "Dark mode",
            "Disable video autoplay",
            "Disable search suggestions tracking",
            "Open links in browser",
            "Hide Alexa for Shopping tab",
            "Fix Amazon manifest conflicts",
            "Hide ads (Pinkfong)",
            "Skip rewarded ads (Pinkfong)",
            "Hide ads (Video Converter)",
            "Skip rewarded ads (Video Converter)",
            "Hide ads (Piano Tiles 2)",
            "Skip rewarded ads (Piano Tiles 2)",
            "Hide ads (piano games)",
            "Skip rewarded ads (piano games)");

    private static final String[] LYNX_APPS = {
            "com.amazon.mShop.android.shopping", "kr.co.smartstudy.", "com.inverseai.video_converter",
            "com.kooapps.pianotiles2gp", "com.ningningstudio.kpopmagictiles"};

    private static String source(String relative) throws IOException {
        // Gradle runs unit tests with the module folder as the working directory.
        Path path = Paths.get("src", "main", "java").resolve(relative);
        return new String(Files.readAllBytes(path), StandardCharsets.UTF_8);
    }

    /** The patch names MenuInfo lists for one app: the rows between its package test and the next app's. */
    private static List<String> rowsOf(String menuInfo, String packagePrefix) {
        int start = menuInfo.indexOf("pkg.startsWith(\"" + packagePrefix + "\")");
        assertTrue("MenuInfo has no branch for " + packagePrefix, start >= 0);
        int end = menuInfo.indexOf("} else if (pkg.startsWith(", start + 1);
        if (end < 0) end = menuInfo.indexOf("rows.add(new String[]{\"Remove ads and trackers\"", start);
        Matcher match = Pattern.compile("rows\\.add\\(new String\\[]\\{\"([^\"]+)\"")
                .matcher(menuInfo.substring(start, end));
        List<String> names = new ArrayList<>();
        while (match.find()) names.add(match.group(1));
        return names;
    }

    private static List<String> lynxRows() throws IOException {
        String menuInfo = source("app/loki/extension/MenuInfo.java");
        List<String> all = new ArrayList<>();
        for (String app : LYNX_APPS) all.addAll(rowsOf(menuInfo, app));
        return all;
    }

    @Test
    public void menuInfoListsExactlyTheExpectedLynxPatches() throws IOException {
        List<String> rows = lynxRows();
        assertEquals(new ArrayList<>(EXPECTED), rows);
    }

    @Test
    public void everyLynxPatchHasADescription() throws IOException {
        for (String name : lynxRows()) {
            String line = PatchBlurbs.of(name);
            assertFalse(name + " has no description in PatchBlurbs", line.isEmpty());
            assertTrue(name + ": one line, ending in a full stop", line.endsWith(".") && !line.contains("\n"));
        }
    }

    /** Every patch name that any app's branch of MenuInfo lists, plus the universal rows at its end. */
    private static List<String> allRows() throws IOException {
        Matcher match = Pattern.compile("rows\\.add\\(new String\\[]\\{\"([^\"]+)\"")
                .matcher(source("app/loki/extension/MenuInfo.java"));
        List<String> names = new ArrayList<>();
        while (match.find()) names.add(match.group(1));
        return names;
    }

    /** The {@code case "..."} labels of one source file. */
    private static List<String> caseLabels(String relative) throws IOException {
        Matcher match = Pattern.compile("case \"([^\"]+)\":").matcher(source(relative));
        List<String> labels = new ArrayList<>();
        while (match.find()) labels.add(match.group(1));
        return labels;
    }

    @Test
    public void everyPatchStatusRowOfEveryAppHasADescription() throws IOException {
        List<String> rows = allRows();
        assertTrue("MenuInfo lists the patches of every app", rows.size() > 40);
        for (String name : rows) {
            assertFalse(name + " has no description in PatchBlurbs", PatchBlurbs.of(name).isEmpty());
        }
    }

    @Test
    public void noDescriptionNamesAPatchThatMenuInfoDoesNotList() throws IOException {
        List<String> rows = allRows();
        for (String name : caseLabels("app/linkedin/extension/PatchBlurbs.java")) {
            assertTrue("PatchBlurbs describes \"" + name + "\", which no Patch status row carries", rows.contains(name));
        }
    }

    @Test
    public void noSwitchNamesAPatchThatMenuInfoDoesNotList() throws IOException {
        List<String> rows = allRows();
        for (String name : caseLabels("app/linkedin/extension/PatchSwitches.java")) {
            assertTrue("PatchSwitches wires \"" + name + "\", which no Patch status row carries", rows.contains(name));
        }
    }

    @Test
    public void thePriceHistoryCardIsWiredToItsSwitch() throws IOException {
        String title = PatchSwitches.host("Price history card");
        assertEquals("Price history card", title);
        // The title must be the one HostPages gives the toggle, or Patch status would never find the row.
        assertTrue(source("app/linkedin/extension/HostPages.java").contains("page.toggle(\"" + title + "\""));
    }

    @Test
    public void theOtherLynxPatchesHaveNoSwitchOfTheirOwn() throws IOException {
        for (String name : lynxRows()) {
            if (name.equals("Price history card")) continue;
            assertNull(name + " has no toggle row; it is always on once applied", PatchSwitches.host(name));
        }
    }
}
