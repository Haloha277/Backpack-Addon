# Backpack-addon

Backpack Atelier is a Minecraft Bedrock **Resource Pack-only** visual asset project.

## Scope
- Target remembered from earlier project context: Minecraft Bedrock Android 1.26.62.
- No Behavior Pack, scripts, custom item registration, recipes, or gameplay changes.
- 12 original 64x64 RGBA backpack concept textures.
- Deterministic manifest UUIDs and generated Bedrock resource-pack manifest.
- GitHub Actions builds on every push to main and uploads both .mcpack and .zip artifacts.

## Technical boundary
A Resource Pack cannot add functional inventory slots, persistent backpack storage,
or an Open button. The backpack images are standalone art assets and are not
automatically shown as new items in vanilla Bedrock. The requested slot counts
are design specifications only.

## Build
Run `python -m pip install Pillow`, then `python build_pack.py`.

Or push to main and download the artifact from the repository's Actions tab.

See build_pack.py and the generated pack's README for details.
