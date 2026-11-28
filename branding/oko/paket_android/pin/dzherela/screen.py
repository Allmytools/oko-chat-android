"""Макети всього екрана розблокування при запуску (з клавіатурою). 360×780 dp, ×3."""
import sys, subprocess, os
sys.path.insert(0, "/tmp/dd2")
from eye import *

SC = 3
W, H = 360, 780
KEYBG = {"svitla": "#E1E6EC", "temna": "#26282D"}   # bgSubtlePrimary (кола клавіш, порожні крапки)
DOT_ON = {"svitla": "#1B1D22", "temna": "#EBEEF2"}  # iconPrimary

OLD = dict(title="Введіть свій PIN-код", sub="Ви маєте 3 спроби", bad="Хибний PIN-код. Ви маєте ще 2 шанси",
           bio="Використати біометрію", forgot="Забули PIN-ко…")
NEW = dict(title="Введіть PIN-код", sub="Залишилось 3 спроби", bad="Неправильний PIN. Залишилось 2 спроби",
           bio="Біометрія", forgot="Забули PIN?")


def lock_icon(x, y, color):
    # узагальнений замок (як «було»), 32 dp
    return (f'<g transform="translate({x} {y})"><path d="M10 14v-3.5a6 6 0 0 1 12 0V14" fill="none" stroke="{color}" stroke-width="2.6"/>'
            f'<rect x="7" y="13.5" width="18" height="14" rx="3" fill="{color}"/></g>')


def backspace(cx, cy, color):
    return (f'<g transform="translate({cx-14} {cy-14}) scale({28/24})"><path d="M8.5 5h11A2.5 2.5 0 0 1 22 7.5v9a2.5 2.5 0 0 1-2.5 2.5h-11L2 12z" '
            f'fill="{color}"/><path d="M11 9l6 6M17 9l-6 6" stroke="{KEYBG_CUR}" stroke-width="1.8" stroke-linecap="round"/></g>')


def screen(th, kind, var="A", st=None, pin_size=4, filled=2, error=False, texts=NEW, gradient=False, tile=False):
    global KEYBG_CUR
    T = THEMES[th]
    KEYBG_CUR = KEYBG[th]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*SC}" height="{H*SC}" viewBox="0 0 {W} {H}" font-family="Roboto">',
         f'<rect width="{W}" height="{H}" fill="{T["canvas"]}"/>']
    if gradient:
        o.append(f'<defs><linearGradient id="bgg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{T["tile_oko"]}"/>'
                 f'<stop offset="1" stop-color="{T["canvas"]}"/></linearGradient></defs><rect width="{W}" height="300" fill="url(#bgg)"/>')
    # рядок стану
    o.append(f'<text x="20" y="22" font-size="13" font-weight="500" fill="{T["text"]}">9:41</text>')
    o.append(f'<rect x="{W-48}" y="12" width="22" height="11" rx="2.5" fill="none" stroke="{T["text"]}" stroke-width="1.2"/>'
             f'<rect x="{W-46}" y="14" width="15" height="7" rx="1" fill="{T["text"]}"/>')
    y = 32 + 20 + 60
    cx = W / 2
    if kind == "bulo":
        o.append(lock_icon(cx - 16, y, T["text"]))
    elif tile:
        o.append(f'<rect x="{cx-32}" y="{y}" width="64" height="64" rx="14" fill="{T["tile_oko"]}"/>')
        o.append(f'<g transform="translate({cx-16} {y+16})">{eye(var, th, st or STATIC, "e1", T["tile_oko"])}</g>')
        y += 32
    else:
        o.append(f'<g transform="translate({cx-16} {y})">{eye(var, th, st or STATIC, "e1", T["canvas"])}</g>')
    y += 32 + 16
    o.append(f'<text x="{cx}" y="{y+21}" text-anchor="middle" font-size="22" font-weight="700" fill="{T["text"]}">{texts["title"]}</text>')
    y += 27 + 8
    o.append(f'<text x="{cx}" y="{y+15}" text-anchor="middle" font-size="14" fill="{T["crit"] if error else T["text2"]}">'
             f'{texts["bad"] if error else texts["sub"]}</text>')
    y += 20 + 24
    rw = pin_size * 14 + (pin_size - 1) * 8
    for i in range(pin_size):
        c = DOT_ON[th] if i < filled else KEYBG[th]
        o.append(f'<circle cx="{cx - rw/2 + 7 + i*22}" cy="{y+7}" r="7" fill="{c}"/>')
    # клавіатура: блок від (кінець заголовка + 40) до 664, клавіша = min(80, (висота − 48) / 4), по центру
    btop = y + 14 + 40
    bh = 664 - btop
    ks = min(80, (bh - 48) / 4)
    top = btop + (bh - (4 * ks + 48)) / 2
    keys = [["1", "2", "3"], ["4", "5", "6"], ["7", "8", "9"], ["", "0", "<"]]
    for r, row in enumerate(keys):
        for c, k in enumerate(row):
            kx = cx + (c - 1) * (ks + 16)
            ky = top + r * (ks + 16) + ks / 2
            if k == "":
                continue
            o.append(f'<circle cx="{kx}" cy="{ky}" r="{ks/2}" fill="{KEYBG[th]}"/>')
            if k == "<":
                o.append(backspace(kx, ky, T["text"]))
            else:
                o.append(f'<text x="{kx}" y="{ky+ks*0.175}" text-anchor="middle" font-size="{ks/2}" font-weight="700" fill="{T["text"]}">{k}</text>')
    # низ: дві текстові кнопки (SpaceAround), 48 dp
    fy = H - 24 - 20 - 48 + 30
    o.append(f'<text x="{W*0.27}" y="{fy}" text-anchor="middle" font-size="16" font-weight="500" fill="{T["text"]}">{texts["bio"]}</text>')
    o.append(f'<text x="{W*0.76}" y="{fy}" text-anchor="middle" font-size="16" font-weight="500" fill="{T["text"]}">{texts["forgot"]}</text>')
    o.append(f'<rect x="{cx-54}" y="{H-12}" width="108" height="4" rx="2" fill="{T["text"]}" opacity="0.5"/>')
    o.append("</svg>")
    return "".join(o)


def render(svg, out):
    p = out + ".svg"
    open(p, "w").write(svg)
    subprocess.run(["rsvg-convert", p, "-o", out], check=True)
    os.remove(p)
