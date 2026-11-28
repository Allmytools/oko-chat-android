"""SVG-шари для Codex: viewBox 0 0 32 32 (= 32 dp). Без масок і фільтрів; сяйво — радіальний градієнт."""
import os, sys
sys.path.insert(0, "/tmp/dd2")
from eye import *

ROOT = sys.argv[1]
HDR = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" width="32" height="32">'


def w(path, body):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write(HDR + body + "</svg>\n")


for th in ["svitla", "temna"]:
    d = f"{ROOT}/A_oko/{th}"
    w(f"{d}/1_sjaivo.svg", f"<defs>{glow_def('sjaivo', A, th)}</defs>{layer_glow(A, 'sjaivo')}")
    w(f"{d}/2_kontur_oka.svg", layer_ring(A, th))
    w(f"{d}/3_vidblysk_zinytsia.svg", layer_glint(A, th))
    w(f"{d}/zbirka_spokii.svg", layer_ring(A, th) + layer_glint(A, th))
    d = f"{ROOT}/B_oko_bulbashka/{th}"
    T = THEMES[th]
    w(f"{d}/1_sjaivo.svg", f"<defs>{glow_def('sjaivo', B, th)}</defs>{layer_glow(B, 'sjaivo')}")
    w(f"{d}/2_kontur_oka.svg", layer_ring(B, th))
    w(f"{d}/3_vidblysk_zinytsia.svg", layer_glint(B, th))
    w(f"{d}/4_bulbashka.svg", layer_bubble(th, T["tile_oko"]))
    w(f"{d}/5_krapky.svg", layer_dots(th))
    w(f"{d}/zbirka_spokii.svg", layer_ring(B, th) + layer_glint(B, th) + layer_bubble(th, T["tile_oko"]) + layer_dots(th))
print("ok")
