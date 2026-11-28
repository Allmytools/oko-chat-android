"""Кадри перегляду: панель «у застосунку» (плитка 64 dp) + «при запуску» (32 dp), ×3, для теми."""
import subprocess, sys, os
sys.path.insert(0, "/tmp/dd2")
from eye import *

SC = 3
PW, PH = 300, 200   # dp на панель


def panel(x0, th, var, st, inapp, sub, sub_crit, uid, tile_kind="oko"):
    T = THEMES[th]
    s = []
    cx = x0 + PW / 2
    lab = "У застосунку · плитка 64 dp" if inapp else "При запуску · 32 dp"
    s.append(f'<text x="{(x0+12)*SC}" y="{18*SC}" font-size="{11*SC}" fill="{T["text2"]}">{lab}</text>')
    top = 40
    if inapp:
        tile = T["tile_oko"] if tile_kind == "oko" else T["tile_gray"]
        s.append(f'<rect x="{(cx-32)*SC}" y="{top*SC}" width="{64*SC}" height="{64*SC}" rx="{14*SC}" fill="{tile}"/>')
        ix, iy, h, bg = cx - 16, top + 16, 64, tile
    else:
        ix, iy, h, bg = cx - 16, top, 32, T["canvas"]
    s.append(f'<g transform="translate({ix*SC} {iy*SC}) scale({SC})">{eye(var, th, st, uid, bg)}</g>')
    ty = top + h + 16
    s.append(f'<text x="{cx*SC}" y="{(ty+21)*SC}" text-anchor="middle" font-size="{22*SC}" font-weight="700" '
             f'fill="{T["text"]}">Введіть свій PIN-код</text>')
    s.append(f'<text x="{cx*SC}" y="{(ty+27+8+15)*SC}" text-anchor="middle" font-size="{14*SC}" '
             f'fill="{T["crit"] if sub_crit else T["text2"]}">{sub}</text>')
    return "".join(s)


def frame_svg(th, var, st, sub, sub_crit, state_label, tile_kind="oko"):
    T = THEMES[th]
    W, H = 2 * PW * SC, PH * SC
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="Roboto">',
         f'<rect width="{W}" height="{H}" fill="{T["canvas"]}"/>',
         f'<line x1="{PW*SC}" y1="{12*SC}" x2="{PW*SC}" y2="{(PH-12)*SC}" stroke="{T["text2"]}" stroke-opacity="0.25" stroke-width="2"/>',
         panel(0, th, var, st, True, sub, sub_crit, "ga", tile_kind),
         panel(PW, th, var, st, False, sub, sub_crit, "gb"),
         f'<text x="{(2*PW-12)*SC}" y="{18*SC}" text-anchor="end" font-size="{11*SC}" font-weight="700" fill="{T["text2"]}">{state_label}</text>',
         "</svg>"]
    return "".join(s)


SUB_OK = "Ви маєте 3 спроби"
SUB_BAD = "Хибний PIN-код. Ви маєте ще 2 шанси"

# Сценарій демо (мс): 0–6000 очікування (2 цикли), 6000–6400 хибний PIN (дихання на паузі), 6400–9400 очікування далі з тієї ж фази, 9400–9700 успіх, 9700–10200 пауза
def demo_state(ms):
    if ms < 6000:
        st, _ = idle(ms); return st, SUB_OK, False, "очікування"
    if ms < 6400:
        _, v0 = idle(6000)
        return wrong(ms - 6000, v0), SUB_BAD, True, "хибний PIN"
    if ms < 9400:
        st, _ = idle(ms - 400); return st, SUB_BAD, True, "очікування"
    _, v0 = idle(9400 - 400)
    return success(min(ms - 9400, 300), v0), "", False, "успіх"


def render(svg, out):
    p = out + ".svg"
    open(p, "w").write(svg)
    subprocess.run(["rsvg-convert", p, "-o", out], check=True)
    os.remove(p)
