import math
from pathlib import Path
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import bpy
from workflow import cube, start

cfg, out = start()
if cfg.get("bake") is not True:
    raise ValueError("Explicit bake consent is required")
bpy.ops.wm.read_factory_settings(use_empty=True)
if cfg.get("demo"):
    obj = cube((0, 0, 0), (1, 1, 1))
else:
    bpy.ops.import_scene.gltf(filepath=str(Path(cfg["glb"]).resolve(strict=True)))
    obj = bpy.context.scene.objects[cfg["object"]]
if obj.type != "MESH" or not obj.data.uv_layers.active:
    raise ValueError("Select an unwrapped mesh")
bpy.ops.object.select_all(action="DESELECT")
obj.select_set(True)
bpy.context.view_layer.objects.active = obj
obj.data = obj.data.copy()
obj.data.shade_smooth()
obj.data.set_sharp_from_angle(angle=math.radians(cfg["crease"]))
material = bpy.data.materials.new("Bake target")
material.use_nodes = True
obj.data.materials.clear()
obj.data.materials.append(material)
nodes = material.node_tree.nodes
target = nodes.new("ShaderNodeTexImage")
target.image = bpy.data.images.new("Normal", width=cfg["size"], height=cfg["size"])
target.image.colorspace_settings.name = "Non-Color"
nodes.active = target
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.samples = 1
# Project a bevelled copy onto the original UVs.
high = obj.copy()
high.data = obj.data.copy()
scene.collection.objects.link(high)
high.select_set(True)
bevel = high.modifiers.new("Rounded edges", "BEVEL")
bevel.width = cfg["radius"]
bevel.segments = 4
bevel.limit_method = "ANGLE"
bpy.ops.object.bake(type="NORMAL", normal_space="TANGENT", use_selected_to_active=True,
                    cage_extrusion=2 * cfg["radius"], max_ray_distance=4 * cfg["radius"], margin=2)
target.image.filepath_raw = str(out / "normal.png")
target.image.file_format = "PNG"
target.image.save()
high.select_set(False)
bpy.ops.export_scene.gltf(filepath=str(out / "prop.glb"), use_selection=True, export_materials="NONE")
