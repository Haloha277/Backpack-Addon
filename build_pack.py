#!/usr/bin/env python3
"""Build a Bedrock RESOURCE-PACK-ONLY backpack visual asset library."""
from __future__ import annotations
import json, shutil, uuid, zipfile
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent
PACK = ROOT / "Backpack_Atelier_Resource_Pack"
TIERS = [
    ("leather", "Leather", 2, "#9A6540", "#D6A16B", "#573A2D", "#E6C08A"),
    ("stone", "Stone", 4, "#777D82", "#B5B9B8", "#41484E", "#D4D5D0"),
    ("coal", "Coal", 4, "#30343A", "#687078", "#171B20", "#AAB2B9"),
    ("copper", "Copper", 6, "#B86F4D", "#E0A17A", "#754432", "#E8C19B"),
    ("iron", "Iron", 8, "#A9ADB0", "#E1E3DF", "#626B70", "#F3E9D7"),
    ("gold", "Gold", 10, "#D6A72C", "#F5D66B", "#87621B", "#FFF0B0"),
    ("redstone", "Redstone", 12, "#A83232", "#E15B50", "#5E2028", "#F5A08A"),
    ("lapis", "Lapis Lazuli", 14, "#345AA8", "#668BD5", "#1E315F", "#A8C6F0"),
    ("diamond", "Diamond", 16, "#35AFA8", "#83E2D7", "#176A70", "#C4FFF0"),
    ("emerald", "Emerald", 18, "#258B55", "#64D58A", "#145238", "#B5F2C3"),
    ("netherite", "Netherite", 20, "#51434E", "#897481", "#29252E", "#C2A7B7"),
    ("obsidian", "Obsidian", 22, "#393052", "#7869A6", "#1B1930", "#B6A8E8"),
]

def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def backpack(path, tier):
    key, label, slots, *colors = tier
    base, light, dark, accent = map(rgb, colors)
    im = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle((14,13,22,51), fill=dark); d.rectangle((42,13,50,51), fill=dark)
    d.rectangle((17,9,23,24), fill=base); d.rectangle((41,9,47,24), fill=base)
    d.rectangle((13,17,50,52), fill=dark); d.rectangle((16,14,47,49), fill=base)
    d.rectangle((19,11,44,15), fill=light); d.rectangle((20,16,43,18), fill=light)
    d.rectangle((21,23,42,39), fill=dark); d.rectangle((23,25,40,37), fill=base)
    d.rectangle((25,27,38,29), fill=light); d.rectangle((25,31,38,33), fill=base)
    d.rectangle((19,39,44,49), fill=dark); d.rectangle((21,40,42,47), fill=base)
    d.rectangle((22,38,41,42), fill=light); d.rectangle((29,42,34,46), fill=accent)
    d.rectangle((30,43,33,45), fill=light)
    d.rectangle((16,19,18,45), fill=light); d.rectangle((45,19,47,45), fill=dark)
    for x in range(22,43,4): d.point((x,48), fill=accent)
    d.rectangle((12,24,15,35), fill=accent); d.rectangle((48,24,51,35), fill=accent)
    d.rectangle((26,6,37,10), fill=dark); d.rectangle((28,7,35,8), fill=accent)
    for i in range(min(6, max(1, (slots+3)//4))):
        x=22+i*4; d.rectangle((x,53,x+1,54), fill=accent)
    d.point((18,16), fill=light); d.point((45,16), fill=light)
    im.save(path, "PNG", optimize=True)

def pack_icon(path):
    im=Image.new("RGBA",(256,256),(24,27,35,255)); d=ImageDraw.Draw(im)
    d.rectangle((24,24,231,231),outline=(85,96,115,255),width=4)
    d.rectangle((55,65,200,207),fill=(42,49,63,255))
    d.rectangle((73,49,182,72),fill=(108,119,137,255))
    d.rectangle((80,79,175,185),fill=(151,105,69,255))
    d.rectangle((91,93,164,157),fill=(83,60,51,255))
    d.rectangle((101,106,154,116),fill=(210,164,111,255))
    d.rectangle((113,157,142,178),fill=(222,185,119,255))
    d.rectangle((121,163,134,172),fill=(255,225,159,255))
    im.save(path,"PNG",optimize=True)

def write_item_atlas(path):
    # Register backpack textures in Bedrock's item atlas for compatible item definitions.
    texture_data = {}
    for key, *_ in TIERS:
        texture_data["backpack_" + key] = {
            "textures": "textures/items/backpacks/" + key + "_backpack"
        }
    atlas = {
        "resource_pack_name": "Backpack Atelier",
        "texture_name": "atlas.items",
        "texture_data": texture_data
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(atlas, indent=2) + "\\n", encoding="utf-8")


def main():
    if PACK.exists(): shutil.rmtree(PACK)
    td=PACK/"textures"/"items"/"backpacks"; td.mkdir(parents=True)
    for tier in TIERS: backpack(td/(tier[0]+"_backpack.png"),tier)
    pack_icon(PACK/"pack_icon.png")
    write_item_atlas(PACK/"textures"/"item_texture.json")
    ns=uuid.UUID("e11d83b7-2ad5-4d58-9e30-55adf6a50b5c")
    manifest={"format_version":2,"header":{"name":"Backpack Atelier",
      "description":"Original RGBA backpack pixel-art asset library. Resource pack only; no gameplay changes.",
      "uuid":str(uuid.uuid5(ns,"backpack-atelier-rp")),"version":[1,0,1],
      "min_engine_version":[1,26,30],
      "pack_scope":"any"},
      "modules":[{"description":"Backpack Atelier visual resources","type":"resources",
      "uuid":str(uuid.uuid5(ns,"backpack-atelier-resources")),"version":[1,0,1]}]}
    (PACK/"manifest.json").write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
    rows="\n".join("| "+name+" | "+str(slots)+" | "+key+"_backpack.png |" for key,name,slots,*_ in TIERS)
    readme="""# Backpack Atelier
Bedrock Edition · Resource Pack only · v1.0.1

This pack contains original transparent RGBA backpack pixel-art assets. It has
NO Behavior Pack, scripts, custom item definitions, recipes, loot tables,
UI injection, cheats, or gameplay changes.

## Important technical limitation
A Resource Pack changes supported client-side assets. It cannot create new
inventory items, add storage slots, save backpack contents, or implement an
Open button. PNGs in textures/items/backpacks are an asset library and are
not automatically registered as in-game items. The slot counts are design
targets, not working inventory capacity.

## Tier concepts
| Tier | Design capacity | Texture |
|---|---:|---|
"""+rows+"""

## Fair-play and achievements
- Resource module only (type: resources).
- No behavior pack directory or script module.
- No x-ray, ore highlighting, transparent solid-block textures, or visibility advantage.
- This pack does not change world settings. Keep cheats and experiments off
  when achievement eligibility matters.
- External packs are not Marketplace content; do not treat this project as
  a guarantee of achievement eligibility.

## Install
1. Download Backpack-Atelier-Resource-Pack.mcpack from the Actions artifact.
2. Open it with Minecraft to import.
3. Activate Backpack Atelier under the world's Resource Packs settings.
4. No Behavior Pack activation is needed.

## Build
Install Pillow with: python -m pip install Pillow
Then run: python build_pack.py
The script creates both .mcpack and .zip files in the repository root.
"""
    (PACK/"README.md").write_text(readme,encoding="utf-8")
    for outname in ("Backpack-Atelier-Resource-Pack.mcpack","Backpack-Atelier-Resource-Pack.zip"):
        out=ROOT/outname
        if out.exists(): out.unlink()
        with zipfile.ZipFile(out,"w",zipfile.ZIP_DEFLATED,compresslevel=9) as z:
            for f in sorted(PACK.rglob("*")):
                if f.is_file(): z.write(f,f.relative_to(PACK).as_posix())
    with zipfile.ZipFile(ROOT/"Backpack-Atelier-Resource-Pack.mcpack") as z:
        names=z.namelist(); m=json.loads(z.read("manifest.json"))
        assert m["modules"][0]["type"]=="resources"
        assert not any("behavior_pack" in n.lower() or "scripts/" in n.lower() for n in names)
        atlas=json.loads(z.read("textures/item_texture.json"))
        assert atlas["texture_name"]=="atlas.items"
        assert len(atlas["texture_data"])==len(TIERS)
        imgs=[n for n in names if n.endswith("_backpack.png")]
        assert len(imgs)==len(TIERS)
        for n in imgs:
            with Image.open(z.open(n)) as im:
                assert im.mode=="RGBA" and im.size==(64,64)
                im.verify()
    print("Built and validated 12 RGBA textures, item atlas, and resource module only.")
    print("Backpack-Atelier-Resource-Pack.mcpack")
    print("Backpack-Atelier-Resource-Pack.zip")

if __name__=="__main__": main()
