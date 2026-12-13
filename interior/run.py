import sys
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import bpy
from workflow import area, camera, cube, render, start

cfg, out = start()
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
sources = {}
if cfg.get("demo"):
    cube((0, 0, -0.05), (4, 5, 0.1))
    cube((0, 2.5, 1.3), (4, 0.1, 2.6))
    cube((1.95, 0, 1.3), (0.1, 5, 2.6))
    cube((0.55, 1.2, 0.4), (1.4, 0.6, 0.8))
    cube((0.55, 1.2, 0.83), (1.48, 0.66, 0.06))
else:
    sources = {k: str(Path(cfg[k]).resolve(strict=True)) for k in ("glb", "hdr")}
    bpy.ops.import_scene.gltf(filepath=sources["glb"])
    scene.world = bpy.data.worlds.new("Sky")
    scene.world.use_nodes = True
    tree = scene.world.node_tree
    env = tree.nodes.new("ShaderNodeTexEnvironment")
    env.image = bpy.data.images.load(sources["hdr"])
    bg = tree.nodes.get("Background")
    tree.links.new(env.outputs["Color"], bg.inputs["Color"])
    bg.inputs["Strength"].default_value = cfg.get("sky_strength", 1.0)

for obj in scene.objects:
    if obj.type == "MESH" and cfg.get("bevel_mm", 0):
        bevel = obj.modifiers.new("Edge highlights", "BEVEL")
        bevel.width = cfg["bevel_mm"] / 1000
        bevel.segments = 3
        bevel.limit_method = "ANGLE"
for window in cfg["windows"]:
    side = window["size"]
    area(window["center"], window["target"], 100 * side ** 2, side, (1, 1, 1))
area(cfg["fill"], cfg["target"], 15, 1.25, (1, 0.79, 0.59))
camera(cfg["eye"], cfg["target"], cfg["lens"])
render(cfg, out, sources, __file__)
