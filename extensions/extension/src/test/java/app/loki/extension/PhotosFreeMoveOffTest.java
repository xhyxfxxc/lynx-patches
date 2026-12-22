/*
 * Copyright (C) 2026 xhyxfxxc
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

package app.loki.extension;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertFalse;
import static org.junit.Assert.assertNotNull;
import static org.junit.Assert.assertTrue;

import org.junit.Test;

import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Collections;

/**
 * Google Photos "Move to free storage" is switched off in Lynx because it can lose photos. Every call below passes a
 * null Context: a method that did anything before looking at the switch would fail with it. A Loki merge that brings
 * the feature back shows up here.
 */
public class PhotosFreeMoveOffTest {
    @Test
    public void theMoveSaysWhyItIsUnavailable() {
        assertTrue(PhotosFreeMove.switchedOff());
        assertNotNull(PhotosFreeMove.unavailable(null));
        assertEquals(PhotosFreeMove.OFF_REASON, PhotosFreeMove.unavailable(null));
    }

    @Test
    public void nothingIsQueuedStartedOrTrashed() {
        assertEquals(0, PhotosFreeMove.add(null, Collections.singletonList((PhotosLibrary.Item) null)));
        assertEquals(0, PhotosFreeMove.retryStopped(null));
        PhotosFreeMove.start(null);
        assertFalse(PhotosFreeMove.running());
        assertFalse(PhotosFreeMove.hasWork(null));
        assertTrue(PhotosFreeMove.oldPhoneFiles(null).isEmpty());
        assertEquals(0, PhotosFreeMove.oldPhoneFilesTrashed(null));
    }

    @Test
    public void theBackgroundServiceIsNotDeclared() throws IOException {
        // Gradle runs unit tests with the module folder as the working directory.
        String patch = new String(Files.readAllBytes(Paths.get("..", "..", "patches", "src", "main", "kotlin", "app",
                "gphotos", "patches", "library", "PhotosNamesPatch.kt")), StandardCharsets.UTF_8);
        assertFalse(patch.contains("dependsOn(freeMoveManifest)"));
    }
}
