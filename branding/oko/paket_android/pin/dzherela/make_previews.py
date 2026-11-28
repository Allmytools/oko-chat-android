import subprocess, sys, os, shutil
sys.path.insert(0, "/tmp/dd2")
from anim import *

P = sys.argv[1]
FPS = 25
DUR = 10200
TMP = "/tmp/dd2/frames"


def gif(src_pattern, out, fps=FPS):
    pal = "/tmp/dd2/pal.png"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-framerate", str(fps), "-i", src_pattern,
                    "-vf", "palettegen=max_colors=220:stats_mode=full", pal], check=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-framerate", str(fps), "-i", src_pattern, "-i", pal,
                    "-lavfi", "paletteuse=dither=none", "-loop", "0", out], check=True)


# 1) демо світла/темна (варіант A)
for th in ["svitla", "temna"]:
    d = f"{TMP}/{th}"
    shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    n = DUR * FPS // 1000
    for i in range(n):
        st, sub, cr, lab = demo_state(i * 1000 / FPS)
        render(frame_svg(th, "A", st, sub, cr, lab), f"{d}/f_{i:04d}.png")
    gif(f"{d}/f_%04d.png", f"{P}/perehliad/demo_A_{th}.gif")

# MP4: світла над темною
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-framerate", str(FPS), "-i", f"{TMP}/svitla/f_%04d.png",
                "-framerate", str(FPS), "-i", f"{TMP}/temna/f_%04d.png", "-filter_complex", "vstack=inputs=2",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", f"{P}/perehliad/demo_A.mp4"],
               check=True)

# 2) цикл очікування, обидва варіанти, лише знаки (×3): плитка й без плитки, світла й темна
d = f"{TMP}/loop"; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
for i in range(3000 * FPS // 1000):
    st, _ = idle(i * 1000 / FPS)
    W, H = 4 * 240, 2 * 260
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="Roboto">']
    for ti, th in enumerate(["svitla", "temna"]):
        T = THEMES[th]
        x0 = ti * 480
        s.append(f'<rect x="{x0}" y="0" width="480" height="{H}" fill="{T["canvas"]}"/>')
        for vi, var in enumerate(["A", "B"]):
            y = vi * 260
            s.append(f'<text x="{x0+14}" y="{y+26}" font-size="18" font-weight="700" fill="{T["text2"]}">{var}</text>')
            s.append(f'<rect x="{x0+24}" y="{y+40}" width="192" height="192" rx="42" fill="{T["tile_oko"]}"/>')
            s.append(f'<g transform="translate({x0+72} {y+88}) scale(3)">{eye(var, th, st, f"l{ti}{vi}a", T["tile_oko"])}</g>')
            s.append(f'<g transform="translate({x0+312} {y+88}) scale(3)">{eye(var, th, st, f"l{ti}{vi}b", T["canvas"])}</g>')
    s.append("</svg>")
    render("".join(s), f"{d}/f_{i:04d}.png")
gif(f"{d}/f_%04d.png", f"{P}/perehliad/ochikuvannia_tsykl_A_B.gif")

# 3) статичні PNG станів (варіант A)
for th in ["svitla", "temna"]:
    render(frame_svg(th, "A", STATIC, SUB_OK, False, "спокій / зменшена анімація"), f"{P}/stany/A_{th}_1_spokii_zmenshena_animatsiia.png")
    st, _ = idle(1500)
    render(frame_svg(th, "A", st, SUB_OK, False, "очікування — найяскравіше"), f"{P}/stany/A_{th}_2_ochikuvannia_maksymum.png")
    _, v0 = idle(6000)
    render(frame_svg(th, "A", wrong(160, v0), SUB_BAD, True, "хибний PIN — мруження"), f"{P}/stany/A_{th}_3_khybnyi_pin.png")
    render(frame_svg(th, "A", success(300, 0.0), "", False, "успіх — розплющування"), f"{P}/stany/A_{th}_4_uspikh.png")
    render(frame_svg(th, "A", STATIC, SUB_OK, False, "фон плитки Element (альтернатива)", tile_kind="gray"), f"{P}/stany/A_{th}_5_plytka_element.png")
print("ok")
