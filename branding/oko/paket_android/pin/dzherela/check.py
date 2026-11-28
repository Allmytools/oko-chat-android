import sys, glob, json
import numpy as np
from PIL import Image
sys.path.insert(0, "/tmp/dd2")
from eye import THEMES


def lum_hex(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return lum_rgb(np.array(c))


def lin(c):
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def lum_rgb(c):
    l = lin(c)
    return 0.2126 * l[..., 0] + 0.7152 * l[..., 1] + 0.0722 * l[..., 2]


def cr(a, b):
    la, lb = lum_hex(a), lum_hex(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def mix(fg, bg, a):
    f = [int(fg[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(bg[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(b[k] + (f[k] - b[k]) * a):02X}" for k in range(3))


res = {"contrast": [], "flash": {}}
for th, T in THEMES.items():
    a = T["accent"]
    for name, bg in [("фон екрана bgCanvasDefault", T["canvas"]), ("плитка OKO bgAccentSubtle", T["tile_oko"]),
                     ("плитка Element bgSubtleSecondary", T["tile_gray"])]:
        res["contrast"].append([th, f"знак {a} на {name} {bg}", round(cr(a, bg), 2), ">= 3"])
        # відблиск на найяскравішому сяйві: отвір ока = фон + акцент з прозорістю 0,55·max
        hole = mix(a, bg, T["glow_max"] * 0.55)
        res["contrast"].append([th, f"відблиск {a} на отворі ока при макс. сяйві {hole} ({name})", round(cr(a, hole), 2), ">= 3"])

# Частота змін яскравості з кадрів демо (25 кадр/с): по кожному пікселю ділянки знака
FPS = 25
for th in THEMES:
    files = sorted(glob.glob(f"/tmp/dd2/frames/{th}/f_*.png"))
    out = {}
    for lab, box in [("плитка 64 dp", (354, 120, 546, 312)), ("32 dp", (1290, 108, 1410, 228))]:
        L = np.stack([lum_rgb(np.asarray(Image.open(f).convert("RGB").crop(box), dtype=float) / 255) for f in files])
        # «спалах» за WCAG: пара протилежних змін ≥ 0,1 відн. яскравості, темніший стан < 0,8
        worst = 0
        H = L.shape[0]
        for px in range(0, L.shape[1], 2):
            for py in range(0, L.shape[2], 2):
                s_ = L[:, px, py]
                # точки розвороту з гістерезисом 0,1
                turns, d, ref = [], 0, s_[0]
                for i, v in enumerate(s_):
                    if d >= 0 and v > ref: ref = v if d > 0 or v > ref else ref
                    if d == 0:
                        if v > s_[0] + 0.1: d, ref = 1, v
                        elif v < s_[0] - 0.1: d, ref = -1, v
                    elif d > 0:
                        if v > ref: ref = v
                        elif v < ref - 0.1:
                            turns.append((i, ref)); d, ref = -1, v
                    else:
                        if v < ref: ref = v
                        elif v > ref + 0.1:
                            turns.append((i, ref)); d, ref = 1, v
                # найбільше розворотів у вікні 1 с (25 кадрів)
                idx = [t[0] for t in turns]
                for k in range(len(idx)):
                    worst = max(worst, sum(1 for j in idx[k:] if j - idx[k] < FPS))
        mean = L.mean(axis=(1, 2))
        out[lab] = {"розворотів_яскравості_за_1с_максимум": int(worst),
                    "середня_яскравість_мін_макс": [round(float(mean.min()), 3), round(float(mean.max()), 3)]}
    res["flash"][th] = out
json.dump(res, open("/tmp/dd2/check.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))
