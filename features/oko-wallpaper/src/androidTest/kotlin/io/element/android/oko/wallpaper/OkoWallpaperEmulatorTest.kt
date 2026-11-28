/*
 * SPDX-License-Identifier: AGPL-3.0-only
 */

package io.element.android.oko.wallpaper

import android.app.ActivityManager
import android.app.Notification
import android.app.NotificationChannel
import android.app.NotificationManager
import android.graphics.Bitmap
import android.graphics.drawable.Icon
import android.os.ParcelFileDescriptor
import android.os.SystemClock
import androidx.activity.ComponentActivity
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.runtime.mutableStateOf
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.toPixelMap
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.test.captureToImage
import androidx.compose.ui.test.junit4.createAndroidComposeRule
import androidx.compose.ui.test.onNodeWithTag
import androidx.compose.ui.test.performScrollToIndex
import androidx.compose.ui.test.performTouchInput
import androidx.compose.ui.test.swipeUp
import androidx.compose.ui.unit.dp
import androidx.core.graphics.drawable.toBitmap
import androidx.test.platform.app.InstrumentationRegistry
import io.element.android.compound.colors.OkoPalette
import io.element.android.compound.colors.SemanticColorsLightDark
import io.element.android.compound.theme.ElementTheme
import io.element.android.compound.theme.Theme
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotEquals
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test
import java.io.File

class OkoWallpaperEmulatorTest {
    @get:Rule
    val compose = createAndroidComposeRule<ComponentActivity>()

    @Test
    fun wallpaperStaysFixedWhileScrollingOnSmallHeap() {
        val activity = compose.activity
        val memory = checkNotNull(activity.getSystemService(ActivityManager::class.java))
        assertTrue("Expected a constrained app heap, got ${memory.memoryClass} MiB", memory.memoryClass <= 256)
        val palette = OkoPalette.branded(SemanticColorsLightDark.default)
        val showWallpaper = mutableStateOf(true)
        compose.setContent {
            ElementTheme(theme = Theme.Light, applySystemBarsUpdate = false, compoundLight = palette.light) {
                Box(Modifier.fillMaxSize().background(Color(0xFFEFEAE2)).testTag("wallpaper-surface")) {
                    OkoTimelineBackground(enabled = showWallpaper.value)
                    LazyColumn(Modifier.fillMaxSize().testTag("test-timeline")) {
                        items(120) { index ->
                            Spacer(
                                Modifier
                                    .height(56.dp)
                                    .fillMaxWidth(0.5f)
                                    .background(if (index % 2 == 0) Color(0xFFD9FDD3) else Color.White)
                                    .testTag("row-$index"),
                            )
                        }
                    }
                }
            }
        }
        compose.waitUntil(timeoutMillis = 12_000) { wallpaperPatch().distinct().size > 8 }
        val before = wallpaperPatch()
        saveScreenshot("low-memory-scroll-before.png")
        val timeline = compose.onNodeWithTag("test-timeline")
        timeline.performScrollToIndex(40)
        compose.onNodeWithTag("row-40").assertExists()
        repeat(4) { timeline.performTouchInput { swipeUp() } }
        assertEquals("The wallpaper must stay fixed when the timeline scrolls", before, wallpaperPatch())
        saveScreenshot("low-memory-scroll-after.png")

        val packageName = activity.packageName
        val measurements = listOf("plain-1" to false, "wallpaper-1" to true, "wallpaper-2" to true, "plain-2" to false)
        for ((name, enabled) in measurements) {
            compose.runOnIdle { showWallpaper.value = enabled }
            timeline.performScrollToIndex(0)
            if (enabled) {
                compose.waitUntil(timeoutMillis = 12_000) { wallpaperPatch().distinct().size > 8 }
            }
            // Warm the list and finish image uploads before the measured gestures.
            timeline.performTouchInput { swipeUp() }
            timeline.performScrollToIndex(0)
            compose.waitForIdle()
            shell("dumpsys gfxinfo $packageName reset")
            timeline.performScrollToIndex(40)
            repeat(4) { timeline.performTouchInput { swipeUp() } }
            compose.waitForIdle()
            val frames = shell("dumpsys gfxinfo $packageName framestats")
            assertTrue("Expected frame timing for $name", frames.contains("Total frames rendered:"))
            File(proofDirectory(), "low-memory-frames-$name.txt").writeText(frames)
        }
    }

    @Test
    fun captureNotificationIconFromFinalApk() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = compose.activity
        val packageName = "com.interatletika.oko.test"
        val appResources = context.packageManager.getResourcesForApplication(packageName)
        val iconId = appResources.getIdentifier("ic_notification", "drawable", packageName)
        assertNotEquals("The final APK must contain its OKO notification icon", 0, iconId)
        val icon = checkNotNull(appResources.getDrawable(iconId, null)).toBitmap()
        val manager = checkNotNull(context.getSystemService(NotificationManager::class.java))
        val channel = "oko-asset-proof"
        val message = "Перевірка значка з готового APK"
        assertTrue("The emulator must allow test notifications", manager.areNotificationsEnabled())
        manager.createNotificationChannel(NotificationChannel(channel, "OKO test", NotificationManager.IMPORTANCE_DEFAULT))
        manager.notify(
            4,
            Notification.Builder(context, channel)
                .setSmallIcon(Icon.createWithBitmap(icon))
                .setContentTitle("OKO test")
                .setContentText(message)
                .build(),
        )
        try {
            val deadline = SystemClock.elapsedRealtime() + 5_000
            var posted = manager.activeNotifications.any { it.id == 4 }
            while (!posted && SystemClock.elapsedRealtime() < deadline) {
                SystemClock.sleep(100)
                posted = manager.activeNotifications.any { it.id == 4 }
            }
            assertTrue("The notification was not posted", posted)
            shell("cmd statusbar expand-notifications")
            // SystemUI can omit the notification card from the accessibility tree while drawing it.
            SystemClock.sleep(2_000)
            instrumentation.uiAutomation.waitForIdle(400, 5_000)
            saveScreenshot("notification-icon.png")
        } finally {
            shell("cmd statusbar collapse")
            manager.cancel(4)
        }
    }

    private fun wallpaperPatch(): List<Color> {
        val map = compose.onNodeWithTag("wallpaper-surface").captureToImage().toPixelMap()
        return (1..10).flatMap { y ->
            (6..9).map { x -> map[map.width * x / 10, map.height * y / 11] }
        }
    }

    private fun proofDirectory(): File = checkNotNull(compose.activity.getExternalFilesDir(null))

    private fun shell(command: String): String {
        val automation = InstrumentationRegistry.getInstrumentation().uiAutomation
        return ParcelFileDescriptor.AutoCloseInputStream(automation.executeShellCommand(command))
            .bufferedReader()
            .use { it.readText() }
    }

    private fun saveScreenshot(name: String) {
        val automation = InstrumentationRegistry.getInstrumentation().uiAutomation
        val bitmap = checkNotNull(automation.takeScreenshot())
        try {
            File(proofDirectory(), name).outputStream().use { file ->
                assertTrue(bitmap.compress(Bitmap.CompressFormat.PNG, 100, file))
            }
        } finally {
            bitmap.recycle()
        }
    }
}
