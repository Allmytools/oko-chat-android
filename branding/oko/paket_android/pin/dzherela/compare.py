import subprocess, sys
sys.path.insert(0, "/tmp/dd2")
from eye import *

OUT = sys.argv[1]
# Комірка: 3 варіанти подачі × 2 знаки, для кожної теми. Масштаб ×3 + реальний 1×.
def cell(x, y, var, th, bg_tile, sc, uid, st=STATIC):
    T = THEMES[th]
    s = []
    if bg_tile:
        s.append(f'<rect x="{x}" y="{y}" width="{64*sc}" height="{64*sc}" rx="{14*sc}" fill="{bg_tile}"/>')
        ox, oy = x + 16 * sc, y + 16 * sc
    else:
        ox, oy = x + 16 * sc, y + 16 * sc
    bg = bg_tile or T["canvas"]
    s.append(f'<g transform="translate({ox} {oy}) scale({sc})">{eye(var, th, st, uid, bg)}</g>')
    return "".join(s)

W, H = 1500, 1010
parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="Roboto">']
parts.append(f'<rect width="{W}" height="{H}" fill="#E9ECEF"/>')
parts.append('<text x="30" y="44" font-size="26" font-weight="700" fill="#1B1D22">ДД2 · знак ока на екрані PIN — варіанти A і B (стан спокою, без сяйва)</text>')
cols = [("Плитка 64 dp · фон Element bgSubtleSecondary", "gray"), ("Плитка 64 dp · фон OKO bgAccentSubtle (рекомендую)", "oko"), ("Без плитки · 32 dp (запуск)", None)]
uid = 0
for ti, th in enumerate(["svitla", "temna"]):
    T = THEMES[th]
    y0 = 70 + ti * 450
    parts.append(f'<rect x="20" y="{y0}" width="{W-40}" height="430" rx="16" fill="{T["canvas"]}"/>')
    parts.append(f'<text x="40" y="{y0+34}" font-size="20" font-weight="700" fill="{T["text"]}">{"Світла тема" if th=="svitla" else "Темна тема"}</text>')
    for vi, var in enumerate(["A", "B"]):
        yy = y0 + 70 + vi * 180
        parts.append(f'<text x="40" y="{yy+100}" font-size="20" font-weight="700" fill="{T["text"]}">{"A · око" if var=="A" else "B · око + бульбашка"}</text>')
        for ci, (lab, kind) in enumerate(cols):
            x = 260 + ci * 410
            if vi == 0:
                parts.append(f'<text x="{x}" y="{y0+60}" font-size="15" fill="{T["text2"]}">{lab}</text>')
            tile = None if kind is None else (T["tile_gray"] if kind == "gray" else T["tile_oko"])
            uid += 1
            if tile:
                parts.append(cell(x, yy, var, th, tile, 2.4, f"g{uid}"))
                uid += 1
                parts.append(cell(x + 190, yy + 46, var, th, tile, 1, f"g{uid}"))
            else:
                parts.append(cell(x, yy + 6, var, th, None, 3, f"g{uid}"))
                uid += 1
                parts.append(cell(x + 150, yy + 54, var, th, None, 1, f"g{uid}"))
parts.append('<text x="30" y="990" font-size="15" fill="#4A4F55">Великі — збільшено (×2,4 плитка, ×3 без плитки); малі поруч — реальний розмір 1× (1 dp = 1 px). Колір знака — iconAccentPrimary OKO.</text>')
parts.append("</svg>")
open("/tmp/dd2/cmp.svg", "w").write("".join(parts))
subprocess.run(["rsvg-convert", "/tmp/dd2/cmp.svg", "-o", OUT], check=True)
