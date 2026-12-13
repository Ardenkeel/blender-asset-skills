# Blender asset skills

Six small recipes for going from source geometry to a render or a runtime asset. Each directory includes a command, a runnable example and checks for the exported files. Start with a new output directory each time.

| Goal | Recipe | Output |
| --- | --- | --- |
| Light a furnished interior | [Interior](interior/SKILL.md) | Cycles PNG and provenance |
| Inspect a scene in its own lighting | [Site camera](judge/SKILL.md) | Camera PNG and provenance |
| Capture rounded edges on a low-poly prop | [Normal bake](prop-bake/SKILL.md) | GLB and tangent normal map |
| Draw four fir cards | [Foliage](fir-atlas/SKILL.md) | Transparent PNG and KTX2 |
| Generate repeatable height fields | [Terrain](terrain/SKILL.md) | UV-mapped GLB |
| Skin a vertical prop at two detail levels | [Rig and LOD](rig-lod/SKILL.md) | Two skinned GLBs |

Use Blender 5.3 in background mode. The atlas uses Python 3.12 with Pillow. Launch from the repository root with trusted local inputs. Use self-contained GLBs and packed Blender files. Keep private files, personal details and credentials out of settings. Review rights before sharing any result.

[Interior gallery](showcase/README.md) · [Code licence (MIT)](LICENSE) · [Guides (CC BY 4.0) and gallery](LICENSE-docs.md)
