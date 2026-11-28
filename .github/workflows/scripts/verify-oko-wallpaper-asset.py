"""Verify the editable OKO PNG resources and their exact Android package bytes."""
import hashlib
import json
from pathlib import Path
import re
import struct
import sys
from zipfile import ZipFile


config_path = Path("branding/oko/wallpaper_khaos/wallpapers.json")
config_bytes = config_path.read_bytes()
config = json.loads(config_bytes)
directory = config["directory"]
if not re.fullmatch(r"[a-zA-Z0-9_-]+(?:/[a-zA-Z0-9_-]+)*", directory):
    raise SystemExit("Use a wallpaper directory relative to wallpapers.json")

for role, size in (("desktop", (3840, 2160)), ("phone", (1290, 2796))):
    name = config[role]
    if not re.fullmatch(r"[a-zA-Z0-9_-]+\.png", name):
        raise SystemExit(f"Invalid wallpaper file name: {name}")
    data = (config_path.parent / directory / name).read_bytes()
    if (
        data[:8] != bytes.fromhex("89504e470d0a1a0a")
        or data[12:16] != b"IHDR"
        or struct.unpack(">II", data[16:24]) != size
    ):
        raise SystemExit(f"Expected a {size[0]}x{size[1]} PNG: {name}")
    if len(sys.argv) == 2 and role == "phone":
        with ZipFile(sys.argv[1]) as apk:
            if apk.read("assets/oko/wallpapers.json") != config_bytes:
                raise SystemExit("Packaged wallpaper settings differ from the source")
            if apk.read(f"assets/oko/{directory}/{name}") != data:
                raise SystemExit("Packaged Android wallpaper bytes differ from the source")
        print(f"APK wallpaper verified: {name}")
    print(f"SHA-256 {role} {hashlib.sha256(data).hexdigest()}  {name}")
