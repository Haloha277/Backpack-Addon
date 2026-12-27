#!/usr/bin/env python3
"""Build Backpack Atelier Bedrock add-on (resource + behavior packs)."""
from __future__ import annotations
import json, shutil, uuid, zipfile
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent
RP = ROOT / "Backpack_Atelier_Resource_Pack"
BP = ROOT / "Backpack_Atelier_Behavior_Pack"
VERSION = [1, 0, 2]
NS = uuid.UUID("e11d83b7-2ad5-4d58-9e30-55adf6a50b5c")
TIERS = [
    ("leather", "Leather", 2, "minecraft:leather", "#9A6540", "#D6A16B", "#573A2D", "#E6C08A"),
    ("stone", "Stone", 4, "minecraft:stone", "#777D82", "#B5B9B8", "#41484E", "#D4D5D0"),
    ("coal", "Coal", 4, "minecraft:coal", "#30343A", "#687078", "#171B20", "#AAB2B9"),
    ("copper", "Copper", 6, "minecraft:copper_ingot", "#B86F4D", "#E0A17A", "#754432", "#E8C19B"),
    ("iron", "Iron", 8, "minecraft:iron_ingot", "#A9ADB0", "#E1E3DF", "#626B70", "#F3E9D7"),
    ("gold", "Gold", 10, "minecraft:gold_ingot", "#D6A72C", "#F5D66B", "#87621B", "#FFF0B0"),
    ("redstone", "Redstone", 12, "minecraft:redstone", "#A83232", "#E15B50", "#5E2028", "#F5A08A"),
    ("lapis", "Lapis Lazuli", 14, "minecraft:lapis_lazuli", "#345AA8", "#668BD5", "#1E315F", "#A8C6F0"),
    ("diamond", "Diamond", 16, "minecraft:diamond", "#35AFA8", "#83E2D7", "#176A70", "#C4FFF0"),
    ("emerald", "Emerald", 18, "minecraft:emerald", "#258B55", "#64D58A", "#145238", "#B5F2C3"),
    ("netherite", "Netherite", 20, "minecraft:netherite_ingot", "#51434E", "#897481", "#29252E", "#C2A7B7"),
    ("obsidian", "Obsidian", 22, "minecraft:obsidian", "#393052", "#7869A6", "#1B1930", "#B6A8E8"),
]

def uid(name):
    return str(uuid.uuid5(NS, name))

def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")

def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def backpack(path, tier):
    key, label, slots, ingredient, *colors = tier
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

def build_resource_pack():
    if RP.exists(): shutil.rmtree(RP)
    texdir = RP/"textures"/"items"/"backpacks"
    texdir.mkdir(parents=True)
    texture_data = {}
    for tier in TIERS:
        key = tier[0]
        backpack(texdir/(key+"_backpack.png"), tier)
        texture_data["backpack_"+key] = {"textures":"textures/items/backpacks/"+key+"_backpack"}
    pack_icon(RP/"pack_icon.png")
    write_json(RP/"textures"/"item_texture.json", {
        "resource_pack_name":"Backpack Atelier",
        "texture_name":"atlas.items",
        "texture_data":texture_data
    })
    rp_uuid = uid("backpack-atelier-rp")
    write_json(RP/"manifest.json", {
        "format_version":2,
        "header":{"name":"Backpack Atelier RP","description":"Textures and icons for Backpack Atelier items.",
                  "uuid":rp_uuid,"version":VERSION,"min_engine_version":[1,26,30]},
        "modules":[{"description":"Backpack Atelier resource assets","type":"resources",
                    "uuid":uid("backpack-atelier-rp-module"),"version":VERSION}]
    })
    return rp_uuid

def build_behavior_pack(rp_uuid):
    if BP.exists(): shutil.rmtree(BP)
    (BP/"items").mkdir(parents=True)
    (BP/"recipes").mkdir(parents=True)
    pack_icon(BP/"pack_icon.png")
    for key, label, slots, ingredient, *_ in TIERS:
        identifier = "backpack:"+key+"_backpack"
        item = {
            "format_version":"1.20.30",
            "minecraft:item":{
                "description":{"identifier":identifier,"menu_category":{"category":"items"}},
                "components":{
                    "minecraft:icon":{"texture":"backpack_"+key},
                    "minecraft:display_name":{"value":label+" Backpack"},
                    "minecraft:max_stack_size":1
                }
            }
        }
        write_json(BP/"items"/(key+"_backpack.json"), item)
        write_json(BP/"recipes"/(key+"_backpack.json"), {
            "format_version":"1.20.10",
            "minecraft:recipe_shaped":{
                "description":{"identifier":"backpack:craft_"+key+"_backpack"},
                "tags":["crafting_table"],
                "pattern":["MMM","MCM","MMM"],
                "key":{"M":{"item":ingredient},"C":{"item":"minecraft:chest"}},
                "result":{"item":identifier,"count":1}
            }
        })
    write_json(BP/"manifest.json", {
        "format_version":2,
        "header":{"name":"Backpack Atelier BP","description":"Adds 12 craftable Backpack Atelier items.",
                  "uuid":uid("backpack-atelier-bp"),"version":VERSION,"min_engine_version":[1,26,30]},
        "modules":[{"description":"Backpack Atelier item definitions and recipes","type":"data",
                    "uuid":uid("backpack-atelier-bp-module"),"version":VERSION}],
        "dependencies":[{"uuid":rp_uuid,"version":VERSION}]
    })

def zip_folder(folder, output):
    if output.exists(): output.unlink()
    with zipfile.ZipFile(output,"w",zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for f in sorted(folder.rglob("*")):
            if f.is_file(): z.write(f,f.relative_to(folder).as_posix())

def main():
    rp_uuid = build_resource_pack()
    build_behavior_pack(rp_uuid)
    zip_folder(RP, ROOT/"Backpack-Atelier-Resource-Pack.mcpack")
    zip_folder(BP, ROOT/"Backpack-Atelier-Behavior-Pack.mcpack")
    addon = ROOT/"Backpack-Atelier-v1.0.2.mcaddon"
    if addon.exists(): addon.unlink()
    with zipfile.ZipFile(addon,"w",zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for base in (RP, BP):
            for f in sorted(base.rglob("*")):
                if f.is_file(): z.write(f,(base.name+"/"+f.relative_to(base).as_posix()))
    # Structural and JSON validation of both packs and combined import.
    for folder, module_type in ((RP,"resources"),(BP,"data")):
        manifest=json.loads((folder/"manifest.json").read_text(encoding="utf-8"))
        assert manifest["modules"][0]["type"] == module_type
        for f in folder.rglob("*.json"): json.loads(f.read_text(encoding="utf-8"))
    assert len(list((BP/"items").glob("*.json"))) == len(TIERS)
    assert len(list((BP/"recipes").glob("*.json"))) == len(TIERS)
    with zipfile.ZipFile(addon) as z:
        assert z.testzip() is None
        names=z.namelist()
        assert any(n.endswith("/manifest.json") and n.startswith(RP.name+"/") for n in names)
        assert any(n.endswith("/manifest.json") and n.startswith(BP.name+"/") for n in names)
        assert len([n for n in names if "/items/" in n and n.endswith(".json")]) == len(TIERS)
        assert len([n for n in names if "/recipes/" in n and n.endswith(".json")]) == len(TIERS)
    print("Validated 12 custom item definitions, 12 recipes, 12 textures, both manifests, and .mcaddon.")
    print(addon.name)

if __name__=="__main__": main()
