/*
 * Copyright (C) 2026 xhyxfxxc
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

package app.pianogames.extension;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertTrue;

import app.pianotiles2.extension.PianoTiles2Rewards;

import org.junit.Test;

import java.io.IOException;
import java.lang.reflect.Method;
import java.lang.reflect.Modifier;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.ArrayList;
import java.util.HashSet;
import java.util.List;
import java.util.Set;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * The piano patches (Piano Tiles 2 and the three piano games) name their extension methods as smali text, which
 * nothing checks when the bundle is built: a renamed class or method would only show as a crash in the patched game.
 * Every such name has to be a public static method here with that signature, and every game the patches support has to
 * have its Patch status rows.
 */
public class PianoHooksTest {
    /** Gradle runs unit tests with the module folder as the working directory. */
    private static final Path PATCHES = Paths.get("..", "..", "patches", "src", "main", "kotlin", "app");

    private static String read(Path path) throws IOException {
        return new String(Files.readAllBytes(path), StandardCharsets.UTF_8);
    }

    private static String descriptor(Class<?> type) {
        if (type == void.class) return "V";
        if (type == boolean.class) return "Z";
        if (type == int.class) return "I";
        if (type.isPrimitive()) throw new IllegalStateException("add the smali letter of " + type);
        return "L" + type.getName().replace('.', '/') + ";";
    }

    /** name(parameters)return of every public static method of the class, the way smali writes it. */
    private static Set<String> smaliMethods(Class<?> type) {
        Set<String> found = new HashSet<String>();
        for (Method method : type.getDeclaredMethods()) {
            int modifiers = method.getModifiers();
            if (!Modifier.isPublic(modifiers) || !Modifier.isStatic(modifiers)) continue;
            StringBuilder text = new StringBuilder(method.getName()).append('(');
            for (Class<?> parameter : method.getParameterTypes()) text.append(descriptor(parameter));
            found.add(text.append(')').append(descriptor(method.getReturnType())).toString());
        }
        return found;
    }

    private static void assertHooksExist(String app, Class<?> extension) throws IOException {
        String constants = read(PATCHES.resolve(app + "/patches/shared/Constants.kt"));
        Matcher declared = Pattern.compile("const val REWARDS = \"L([^;]+);\"").matcher(constants);
        assertTrue(app + " declares no REWARDS class", declared.find());
        assertEquals(extension.getName(), declared.group(1).replace('/', '.'));

        // Hide ads calls the helper too (Piano Tiles 2 answers for an interstitial), so both patch files are read.
        String patch = read(PATCHES.resolve(app + "/patches/rewarded/SkipRewardedAdsPatch.kt"))
                + read(PATCHES.resolve(app + "/patches/ads/HideAdsPatch.kt"));
        Matcher hook = Pattern.compile("\\$REWARDS->(\\w+\\([^)]*\\)[^\\s\"]+)").matcher(patch);
        Set<String> methods = smaliMethods(extension);
        int calls = 0;
        while (hook.find()) {
            calls++;
            assertTrue(app + " calls " + hook.group(1) + ", which " + extension.getSimpleName() + " does not have",
                    methods.contains(hook.group(1)));
        }
        assertTrue(app + ": no extension call found in the patch", calls > 0);
    }

    @Test
    public void everyHookCallsAnExtensionMethodThatExists() throws IOException {
        assertHooksExist("pianotiles2", PianoTiles2Rewards.class);
        assertHooksExist("pianogames", PianoGamesRewards.class);
    }

    @Test
    public void everySupportedGameHasItsPatchStatusRows() throws IOException {
        List<String> packages = new ArrayList<String>();
        for (String app : new String[]{"pianotiles2", "pianogames"}) {
            Matcher found = Pattern.compile("(?:packageName = |const val PACKAGE = )\"([^\"]+)\"")
                    .matcher(read(PATCHES.resolve(app + "/patches/shared/Constants.kt")));
            while (found.find()) packages.add(found.group(1));
        }
        assertEquals(packages.toString(), 4, packages.size());

        String menuInfo = read(Paths.get("src", "main", "java", "app", "loki", "extension", "MenuInfo.java"));
        for (String name : packages) {
            assertTrue("MenuInfo has no branch for " + name, menuInfo.contains("pkg.startsWith(\"" + name + "\")"));
        }
    }
}
