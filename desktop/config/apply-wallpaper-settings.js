(() => {
    const base = new URL(okoWallpaperSettings.directory + "/", document.currentScript.src);
    for (const role of ["desktop", "phone"]) {
        const url = new URL(okoWallpaperSettings[role], base);
        document.documentElement.style.setProperty("--oko-wallpaper-" + role + "-image", "url(" + JSON.stringify(url.href) + ")");
    }
})();
