"""ДД2 — око OKO для екрана PIN. Геометрія в одиницях 32×32 (1 одиниця = 1 dp при значку 32 dp)."""
import math

THEMES = {
    "svitla": dict(accent="#008069", canvas="#FFFFFF", tile_gray="#F0F2F5", tile_oko="#EEF8F5",
                   text="#1B1D22", text2="#656D77", crit="#D51928", glow_max=0.30),
    "temna": dict(accent="#21C063", canvas="#101317", tile_gray="#1D1F24", tile_oko="#04200F",
                  text="#EBEEF2", text2="#808994", crit="#FD3E3C", glow_max=0.38),
}

# Варіант A — око без бульбашки (пропорції B5c: товщина/радіус 0,46; відблиск 0,27 r, зсув 0,33 r)
A = dict(cx=16.0, cy=16.0, r=9.2, sw=4.25, gx=19.01, gy=12.99, gr=2.48, glow_r=15.5)

# Варіант B — повний B5c (око + бульбашка) у 32 одиницях
S_B = 30 / 61.8
def b_map(x, y):
    return (16 + (x - 53.2) * S_B, 16 + (y - 53.7) * S_B)
_bc = b_map(53, 51)
_bg = b_map(60.48, 43.52)
B = dict(cx=_bc[0], cy=_bc[1], r=22.88 * S_B, sw=10.56 * S_B, gx=_bg[0], gy=_bg[1], gr=6.16 * S_B, glow_r=16.0)
B_BUBBLE = "M55 53h17a8 8 0 0 1 8 8v8a8 8 0 0 1-8 8h-13l-7 6v-6.6a8 8 0 0 1-5-7.4v-8a8 8 0 0 1 8-8z"
B_DOTS = [(55.5, 65), (63.5, 65), (71.5, 65)]


def f(v):
    return f"{v:.3f}".rstrip("0").rstrip(".")


def glow_def(gid, g, th):
    m = THEMES[th]["glow_max"]
    a = THEMES[th]["accent"]
    ring_out = (g["r"] + g["sw"] / 2) / g["glow_r"]
    return (f'<radialGradient id="{gid}" cx="{f(g["cx"])}" cy="{f(g["cy"])}" r="{f(g["glow_r"])}" '
            f'gradientUnits="userSpaceOnUse">'
            f'<stop offset="0" stop-color="{a}" stop-opacity="{f(m * 0.55)}"/>'
            f'<stop offset="{f(ring_out)}" stop-color="{a}" stop-opacity="{f(m)}"/>'
            f'<stop offset="1" stop-color="{a}" stop-opacity="0"/></radialGradient>')


def layer_glow(g, gid):
    return f'<circle cx="{f(g["cx"])}" cy="{f(g["cy"])}" r="{f(g["glow_r"])}" fill="url(#{gid})"/>'


def layer_ring(g, th):
    return (f'<circle cx="{f(g["cx"])}" cy="{f(g["cy"])}" r="{f(g["r"])}" fill="none" '
            f'stroke="{THEMES[th]["accent"]}" stroke-width="{f(g["sw"])}"/>')


def layer_glint(g, th):
    return f'<circle cx="{f(g["gx"])}" cy="{f(g["gy"])}" r="{f(g["gr"])}" fill="{THEMES[th]["accent"]}"/>'


def layer_bubble(th, bg):
    t = f'translate({f(16 - 53.2 * S_B)} {f(16 - 53.7 * S_B)}) scale({f(S_B)})'
    return (f'<g transform="{t}"><path d="{B_BUBBLE}" fill="{bg}" stroke="{THEMES[th]["accent"]}" stroke-width="3.2"/></g>')


def layer_dots(th):
    t = f'translate({f(16 - 53.2 * S_B)} {f(16 - 53.7 * S_B)}) scale({f(S_B)})'
    c = "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="{THEMES[th]["accent"]}"/>' for x, y in B_DOTS)
    return f'<g transform="{t}">{c}</g>'


def scale_about(cx, cy, sx, sy=None):
    sy = sx if sy is None else sy
    return f'translate({f(cx)} {f(cy)}) scale({f(sx)} {f(sy)}) translate({f(-cx)} {f(-cy)})'


def eye(var, th, st, gid, bg):
    """st: glow_a, glow_s, glint_s, glint_a, ring_s, eye_sy. Повертає SVG-групу в 32 одиницях."""
    g = A if var == "A" else B
    out = [f'<defs>{glow_def(gid, g, th)}</defs>']
    if st["glow_a"] > 0.001:
        out.append(f'<g opacity="{f(st["glow_a"])}" transform="{scale_about(g["cx"], g["cy"], st["glow_s"])}">'
                   f'{layer_glow(g, gid)}</g>')
    inner = layer_ring(g, th)
    if st["glint_a"] > 0.001:
        inner += (f'<g opacity="{f(st["glint_a"])}" transform="{scale_about(g["gx"], g["gy"], st["glint_s"])}">'
                  f'{layer_glint(g, th)}</g>')
    eye_t = scale_about(g["cx"], g["cy"], st["ring_s"], st["ring_s"] * st["eye_sy"])
    out.append(f'<g opacity="{f(st.get("eye_a", 1))}" transform="{eye_t}">{inner}</g>')
    if var == "B":
        out.append(layer_bubble(th, bg) + layer_dots(th))
    return "".join(out)


# ---------- криві й стани ----------
def bezier(x1, y1, x2, y2):
    def bx(t): return 3 * (1 - t) ** 2 * t * x1 + 3 * (1 - t) * t ** 2 * x2 + t ** 3
    def by(t): return 3 * (1 - t) ** 2 * t * y1 + 3 * (1 - t) * t ** 2 * y2 + t ** 3
    def ease(x):
        if x <= 0: return 0.0
        if x >= 1: return 1.0
        lo, hi = 0.0, 1.0
        for _ in range(40):
            m = (lo + hi) / 2
            if bx(m) < x: lo = m
            else: hi = m
        return by((lo + hi) / 2)
    return ease

EASE_IN_OUT = bezier(0.42, 0, 0.58, 1)    # дихання
EASE_OUT = bezier(0.0, 0, 0.2, 1)         # закриття (мруження)
STANDARD = bezier(0.4, 0, 0.2, 1)         # розплющування, успіх

IDLE_HALF = 1500   # мс — наростання; ще 1500 — спад; цикл 3000


def idle(ms):
    t = ms % (2 * IDLE_HALF)
    v = EASE_IN_OUT(t / IDLE_HALF) if t < IDLE_HALF else 1 - EASE_IN_OUT((t - IDLE_HALF) / IDLE_HALF)
    return dict(glow_a=v, glow_s=0.92 + 0.14 * v, glint_s=1 + 0.18 * v, glint_a=1, ring_s=1, eye_sy=1), v


def wrong(ms, v0):
    """ms 0..400; v0 — рівень дихання в момент помилки; сяйво на паузі (не змінюється), дихання потім продовжується з тієї ж фази. Мруження неглибоке (0,78), щоб край кільця
    не «пробігав» через пікселі: кожна точка змінює яскравість лише раз туди й раз назад."""
    st = dict(glow_s=0.92 + 0.14 * v0, glint_s=1.0, ring_s=1)
    if ms < 120:
        p = EASE_OUT(ms / 120)
        st.update(eye_sy=1 - 0.22 * p, glint_a=1 - 0.7 * p, glow_a=v0)
    elif ms < 200:
        st.update(eye_sy=0.78, glint_a=0.3, glow_a=v0)
    else:
        p = STANDARD(min(1, (ms - 200) / 200))
        st.update(eye_sy=0.78 + 0.22 * p, glint_a=0.3 + 0.7 * p, glow_a=v0)
    return st


def success(ms, v0):
    p = STANDARD(min(1, ms / 300))
    return dict(glow_a=v0 + (1 - v0) * p, glow_s=(0.92 + 0.14 * v0) + (1.12 - 0.92 - 0.14 * v0) * p,
                glint_s=(1 + 0.18 * v0) + (1.3 - 1 - 0.18 * v0) * p, glint_a=1, ring_s=1 + 0.12 * p, eye_sy=1)


STATIC = dict(glow_a=0, glow_s=1, glint_s=1, glint_a=1, ring_s=1, eye_sy=1)
