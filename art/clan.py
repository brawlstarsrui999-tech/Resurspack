"""Rebuild Clan models from an adjacent ClanPlugin checkout and 16x16 PNGs."""
from hashlib import sha1
import json
from pathlib import Path
import re
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT.parent / "ClanPlugin"
SOURCE = PLUGIN / "src/main/java/ru/clanplugin/gui/ClanIcon.java"
icons = [(name.lower(), int(key), item.lower()) for name, key, item in
         re.findall(r"(\w+)\((\d+), Material\.(\w+)\)", SOURCE.read_text(encoding="utf-8"))]
if not icons or len(icons) != len({key for _, key, _ in icons}) or len(icons) != len({item for _, _, item in icons}):
    raise ValueError("Expected distinct ClanIcon IDs and base materials")
if {name for name, _, _ in icons} != {p.stem for p in (ROOT / "clan").glob("*.png")}:
    raise ValueError("Icon keys and texture filenames differ")


def encode(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()


def model(texture):
    return {"parent": "minecraft:item/generated", "textures": {"layer0": texture}}


def publish(filename, files, original):
    path = ROOT / filename
    tmp = path.with_suffix(".tmp")
    with ZipFile(tmp, "w") as archive:
        for name, data in {**original, **files}.items():
            archive.writestr(ZipInfo(name), data, compress_type=ZIP_DEFLATED, compresslevel=9)
    with ZipFile(tmp) as archive:
        if archive.testzip() or any(archive.read(n) != d for n, d in original.items()):
            raise ValueError("Archive verification failed")
    tmp.replace(path)
    checksum = sha1(path.read_bytes()).hexdigest()
    (ROOT / (filename + ".sha1")).write_text(f"{checksum}  {filename}\n", encoding="ascii")
    print(filename, checksum, len(files), "new entries,", len(original), "preserved")


full = "TwixRPG-Full.zip"
with ZipFile(ROOT / full) as archive:
    if len(archive.namelist()) != len(set(archive.namelist())):
        raise ValueError("Duplicate paths in input archive")
    original = {n: archive.read(n) for n in archive.namelist() if not n.startswith("assets/clan/")}

common, modern, legacy = {}, {}, {}
for icon, key, item in icons:
    texture = (ROOT / "clan" / (icon + ".png")).read_bytes()
    if not texture.startswith(b"\x89PNG\r\n\x1a\n") or texture[16:24] != (16).to_bytes(4, "big") * 2:
        raise ValueError(f"Invalid texture {icon}")
    location = "clan:item/" + icon
    common[f"assets/clan/textures/item/{icon}.png"] = texture
    common[f"assets/clan/models/item/{icon}.json"] = encode(model(location))
    modern[f"assets/clan/items/{icon}.json"] = encode({
        "model": {"type": "minecraft:model", "model": location}
    })
    # A legacy predicate is a lower bound. Restore the default model after this ID.
    vanilla = model("minecraft:item/" + item)
    legacy[f"assets/clan/models/item/default/{item}.json"] = encode(vanilla)
    legacy[f"assets/minecraft/models/item/{item}.json"] = encode({
        **vanilla, "overrides": [
            {"predicate": {"custom_model_data": key}, "model": location},
            {"predicate": {"custom_model_data": key + 1}, "model": "clan:item/default/" + item}
        ]
    })

legacy["pack.mcmeta"] = encode({"pack": {"pack_format": 34, "description": "TwixRPG • Clan 1.21.1"}})
publish(full, {**common, **modern}, original)
publish("Clan-1.21.1.zip", {**common, **legacy}, {})
