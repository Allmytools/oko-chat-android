/*
 * SPDX-License-Identifier: AGPL-3.0-only
 */

package io.element.android.oko.wallpaper

import android.app.ActivityManager
import android.content.res.AssetManager
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.graphics.Canvas
import android.graphics.Paint
import android.graphics.RectF
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.BoxScope
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.lazy.LazyListState
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.produceState
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clipToBounds
import androidx.compose.ui.draw.drawBehind
import androidx.compose.ui.geometry.CornerRadius
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.ImageBitmap
import androidx.compose.ui.graphics.asAndroidBitmap
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.graphics.toArgb
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.platform.LocalInspectionMode
import androidx.compose.ui.unit.dp
import io.element.android.compound.theme.ElementTheme
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import org.json.JSONObject

private const val WALLPAPER_SETTINGS = "oko/wallpapers.json"
private val lightAccent = Color(0xFF008069)
private val wallpaperBase = Color(0xFFEFEAE2)

@Composable
fun BoxScope.OkoTimelineBackground(
    enabled: Boolean,
    listState: LazyListState? = null,
    isServiceRow: (Int) -> Boolean = { false },
) {
    val colors = ElementTheme.colors
    if (!enabled || !colors.isLight || colors.bgAccentRest != lightAccent) return

    val serviceBackdrop = colors.bgCanvasDefault.copy(alpha = 0.96f)
    val context = LocalContext.current
    val assets = context.assets
    val lowRam = remember(context) { context.getSystemService(ActivityManager::class.java)?.isLowRamDevice == true }

    BoxWithConstraints(Modifier.matchParentSize()) {
        val (width, height) = with(LocalDensity.current) { maxWidth.roundToPx() to maxHeight.roundToPx() }
        val sampleSize = if (lowRam || (width <= 322 && height <= 699)) 4 else 2
        val bitmap = if (LocalInspectionMode.current) {
            remember(assets, sampleSize, width, height) { decodeWallpaper(assets, sampleSize, width, height) }
        } else {
            val loaded by produceState<ImageBitmap?>(null, assets, sampleSize, width, height) {
                value = withContext(Dispatchers.IO) { decodeWallpaper(assets, sampleSize, width, height) }
            }
            loaded
        }
        if (bitmap == null || bitmap.asAndroidBitmap().hasAlpha()) {
            Spacer(Modifier.matchParentSize().background(wallpaperBase))
        }
        if (bitmap != null) {
            Image(
                bitmap = bitmap,
                contentDescription = null,
                modifier = Modifier.fillMaxSize(),
                alignment = Alignment.Center,
                contentScale = ContentScale.Crop,
            )
        }
        if (listState != null) {
            Spacer(
                Modifier.fillMaxSize().clipToBounds().drawBehind {
                    val layout = listState.layoutInfo
                    val inset = 8.dp.toPx()
                    for (item in layout.visibleItemsInfo) {
                        if (!isServiceRow(item.index)) continue
                        val fromStart = item.offset + layout.beforeContentPadding
                        val top = if (layout.reverseLayout) layout.viewportSize.height - fromStart - item.size else fromStart
                        drawRoundRect(
                            color = serviceBackdrop,
                            topLeft = Offset(inset, top.toFloat()),
                            size = Size((size.width - inset * 2).coerceAtLeast(0f), item.size.toFloat()),
                            cornerRadius = CornerRadius(inset),
                        )
                    }
                },
            )
        }
    }
}

private fun decodeWallpaper(assets: AssetManager, sampleSize: Int, width: Int, height: Int): ImageBitmap? {
    val settings = assets.open(WALLPAPER_SETTINGS).bufferedReader().use { JSONObject(it.readText()) }
    val directory = settings.getString("directory")
    val filename = settings.getString("phone")
    val decoded = assets.open("oko/$directory/$filename").use { input ->
        val options = BitmapFactory.Options().apply { inSampleSize = sampleSize }
        BitmapFactory.decodeStream(input, null, options)
    } ?: return null

    // Keep the decoded size on large viewports. On small viewports, prepare an opaque
    // center crop once so the renderer can draw it at 1:1 as the list scrolls.
    if (width !in 1..decoded.width || height !in 1..decoded.height) return decoded.asImageBitmap()

    val scale = maxOf(width.toFloat() / decoded.width, height.toFloat() / decoded.height)
    val scaledWidth = decoded.width * scale
    val scaledHeight = decoded.height * scale
    val left = (width - scaledWidth) / 2
    val top = (height - scaledHeight) / 2
    val cropped = Bitmap.createBitmap(width, height, Bitmap.Config.ARGB_8888)
    val canvas = Canvas(cropped)
    canvas.drawColor(wallpaperBase.toArgb())
    canvas.drawBitmap(decoded, null, RectF(left, top, left + scaledWidth, top + scaledHeight), Paint(Paint.FILTER_BITMAP_FLAG))
    cropped.setHasAlpha(false)
    decoded.recycle()
    return cropped.asImageBitmap()
}
