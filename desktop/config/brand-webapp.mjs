import { copyFile, cp, mkdir, readFile, writeFile } from "node:fs/promises";
import { join } from "node:path";
import { linkWallpaper, wallpaperFiles, wallpaperSettings, wallpaperSource } from "./wallpaper.mjs";

const [webapp] = process.argv.slice(2);
if (!webapp) {
    throw new Error("Usage: node desktop/config/brand-webapp.mjs <webapp>");
}

const brand = new URL("../../branding/oko/desktop/", import.meta.url);
const destination = join(webapp, "themes", "oko");
const images = join(destination, wallpaperSettings.directory);
await linkWallpaper(webapp);
await mkdir(images, { recursive: true });

for (const folder of ["login", "home", "icons"]) {
    await cp(new URL(folder + "/", brand), join(destination, folder), { recursive: true });
}
await cp(new URL("./fonts/", import.meta.url), join(destination, "fonts"), { recursive: true });
await copyFile(new URL("wallpaper/oko-wallpaper.css", brand), join(destination, "oko-wallpaper.css"));
for (const file of wallpaperFiles) {
    await copyFile(new URL(file, wallpaperSource), join(images, file));
}

const loader = await readFile(new URL("./apply-wallpaper-settings.js", import.meta.url), "utf8");
await writeFile(
    join(destination, "oko-wallpapers.js"),
    "const okoWallpaperSettings = " + JSON.stringify(wallpaperSettings, null, 4) + ";\n\n" + loader,
);
