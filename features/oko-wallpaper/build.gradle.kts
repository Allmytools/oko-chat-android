/*
 * SPDX-License-Identifier: AGPL-3.0-only
 */

import extension.AssetCopyTask
import groovy.json.JsonSlurper

plugins {
    id("io.element.android-compose-library")
}

android {
    namespace = "io.element.android.oko.wallpaper"
    testNamespace = "io.element.android.oko.wallpaper.test"
    defaultConfig.testInstrumentationRunner = "androidx.test.runner.AndroidJUnitRunner"
}

val wallpaperFolder = rootProject.layout.projectDirectory.dir("branding/oko/wallpaper_khaos")
val wallpaperSettings = wallpaperFolder.file("wallpapers.json")
val wallpaperConfig = JsonSlurper().parseText(providers.fileContents(wallpaperSettings).asText.get()) as Map<*, *>
val wallpaperDirectory = wallpaperConfig.getValue("directory") as String
val phoneWallpaper = wallpaperConfig.getValue("phone") as String
require(Regex("[a-zA-Z0-9_-]+(/[a-zA-Z0-9_-]+)*").matches(wallpaperDirectory))
require(Regex("[a-zA-Z0-9_-]+\\.png").matches(phoneWallpaper))

androidComponents {
    onVariants { variant ->
        val variantName = variant.name.replaceFirstChar { it.uppercaseChar() }
        val copySettings = tasks.register<AssetCopyTask>("copy${variantName}OkoWallpaperSettings") {
            inputFile.set(wallpaperSettings)
            targetFileName.set("oko/wallpapers.json")
        }
        val copyPhoneWallpaper = tasks.register<AssetCopyTask>("copy${variantName}OkoPhoneWallpaper") {
            inputFile.set(wallpaperFolder.file("$wallpaperDirectory/$phoneWallpaper"))
            targetFileName.set("oko/$wallpaperDirectory/$phoneWallpaper")
        }
        variant.sources.assets?.addGeneratedSourceDirectory(copySettings, AssetCopyTask::outputDirectory)
        variant.sources.assets?.addGeneratedSourceDirectory(copyPhoneWallpaper, AssetCopyTask::outputDirectory)
    }
}

dependencies {
    implementation(projects.libraries.compound)
    implementation(libs.coroutines.core)
    androidTestImplementation(libs.androidx.activity.activity)
    androidTestImplementation(libs.androidx.compose.ui.test.junit)
    androidTestImplementation(libs.test.runner)
}
