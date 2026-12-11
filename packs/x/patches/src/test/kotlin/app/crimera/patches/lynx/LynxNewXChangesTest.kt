// Copyright (C) 2026 xhyxfxxc
// SPDX-License-Identifier: GPL-3.0-or-later
package app.crimera.patches.lynx

import app.crimera.patches.newx.settings.NewXValidationInputs
import app.crimera.patches.newx.translation.newXTranslatorPatch
import app.morphe.patcher.patch.ApkArchitecture
import app.morphe.patcher.patch.InstallerType
import app.morphe.patcher.patch.PatchAvailability
import java.nio.file.Files
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertFalse
import kotlin.test.assertTrue

// Pins the Lynx changes of 3.12.0-lynx.1 in the NewX half (see packs/x/LYNX.md). Upstream's own tests do not
// cover them, because upstream ships the opposite behaviour.
class LynxNewXChangesTest {
    private fun source(relativePath: String): String =
        Files.readString(NewXValidationInputs.repositoryRoot().resolve(relativePath))

    @Test
    fun `NewX Translator is off by default and stays unavailable on a mount install`() {
        assertEquals("NewX: Translator", newXTranslatorPatch.name)
        assertFalse(newXTranslatorPatch.default, "Lynx ships the Translator patch off by default")
        InstallerType.entries.forEach { installer ->
            val expected = if (installer == InstallerType.MOUNT) PatchAvailability.UNAVAILABLE else PatchAvailability.DISABLED
            ApkArchitecture.entries.forEach { arch ->
                assertEquals(
                    expected,
                    newXTranslatorPatch.availability?.resolve(installer, arch) ?: PatchAvailability.DISABLED,
                    "Translator: $installer / $arch",
                )
            }
        }
    }

    @Test
    fun `quality-of-life flag patch no longer forces the Grok analyze timelines flag`() {
        val text = source(
            "patches/src/main/kotlin/app/crimera/patches/newx/misc/featureflags/QualityOfLifeFeatureFlagsPatch.kt",
        )
        assertFalse(
            text.contains("grok_android_analyze_timelines_enabled"),
            "the patch description names no Grok feature, so the patch must not switch one on",
        )
        // The flags the description does name are still set (the test must not pass on an emptied patch).
        assertTrue(text.contains("x_lite_profile_photos_videos_tabs_enabled"))
        assertTrue(text.contains("x_lite_share_post_screenshot_enabled"))
    }

    @Test
    fun `crash handler no longer copies the crash report to the public Downloads folder`() {
        val text = source(
            "extensions/newx/src/main/java/app/morphe/extension/newx/misc/NewXCrashHandler.java",
        )
        listOf("exportToDownloads", "MediaStore", "getExternalStoragePublicDirectory", "DIRECTORY_DOWNLOADS").forEach {
            assertFalse(text.contains(it), "NewXCrashHandler must not use $it")
        }
        // The private file, the notification and its Share and Copy actions stay.
        assertTrue(text.contains("showCrashNotification"))
        assertTrue(text.contains("\"Share\""))
        assertTrue(text.contains("\"Copy\""))
    }
}
