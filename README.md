# Backpack Atelier

Minecraft Bedrock Edition · Custom item add-on · v1.0.2

## What's included
- 12 custom backpack items in a Behavior Pack.
- 12 matching 64×64 RGBA backpack icons in a Resource Pack.
- 12 shaped crafting recipes (8 tier materials surrounding 1 chest).
- Both packs are linked by manifest dependency and packaged as one `.mcaddon`.

## Items and recipes
| Backpack | Recipe material | Original design capacity |
|---|---|---:|
| Leather | Leather | 2 |
| Stone | Stone | 4 |
| Coal | Coal | 4 |
| Copper | Copper ingot | 6 |
| Iron | Iron ingot | 8 |
| Gold | Gold ingot | 10 |
| Redstone | Redstone | 12 |
| Lapis Lazuli | Lapis Lazuli | 14 |
| Diamond | Diamond | 16 |
| Emerald | Emerald | 18 |
| Netherite | Netherite ingot | 20 |
| Obsidian | Obsidian | 22 |

**Important:** These are currently collectible/craftable custom items with icons. The numbers above are design labels only; the items do not yet provide extra inventory slots, persistent storage, or an openable backpack UI.

## Install
1. Download `Backpack-Atelier-v1.0.2.mcaddon` from the latest successful GitHub Actions run.
2. Open the `.mcaddon` with Minecraft to import both packs.
3. In a world, activate **Backpack Atelier BP** under Behavior Packs. Its dependency should activate **Backpack Atelier RP** automatically; verify both are enabled.
4. Find the 12 items in Creative inventory under Items, or craft them at a crafting table using the recipes above.
5. With cheats enabled, you can also use `/give @s backpack:leather_backpack` (replace the suffix with another tier).

## Build
Install Pillow with `python -m pip install Pillow`, then run `python build_pack.py`.
The script builds the two individual `.mcpack` files and the combined `.mcaddon`.
