import sys
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import bpy
from workflow import start

cfg, out = start()
bpy.ops.wm.read_factory_settings(use_empty=True)
if cfg.get("demo"):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, location=(0, 0, 1))
    obj = bpy.context.object
else:
    bpy.ops.import_scene.gltf(filepath=str(Path(cfg["glb"]).resolve(strict=True)))
    obj = bpy.context.scene.objects[cfg["object"]]
if obj.type != "MESH" or obj.parent or obj.modifiers or obj.data.shape_keys or obj.vertex_groups:
    raise ValueError("Use an unrigged static mesh without modifiers or shape keys")
bpy.ops.object.select_all(action="DESELECT")
obj.select_set(True)
bpy.context.view_layer.objects.active = obj
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
lo = min(v.co.z for v in obj.data.vertices)
hi = max(v.co.z for v in obj.data.vertices)
if hi <= lo or not 0 < cfg["ratio"] < 1:
    raise ValueError("Need a vertical span and ratio between zero and one")
center = obj.data.vertices[0].co.copy()
center.zero()
for vertex in obj.data.vertices:
    center += vertex.co / len(obj.data.vertices)
bpy.ops.object.armature_add(enter_editmode=True, location=(0, 0, 0))
rig = bpy.context.object
bones = rig.data.edit_bones
base = bones[0]
base.name = "Base"
base.head = (center.x, center.y, lo)
base.tail = (center.x, center.y, (lo + hi) / 2)
tip = bones.new("Tip")
tip.head, tip.tail = base.tail, (center.x, center.y, hi)
tip.parent = base
tip.use_connect = True
bpy.ops.object.mode_set(mode="OBJECT")
for index, ratio in enumerate((1.0, cfg["ratio"])):
    mesh = obj.copy()
    mesh.data = obj.data.copy()
    bpy.context.collection.objects.link(mesh)
    bpy.ops.object.select_all(action="DESELECT")
    mesh.select_set(True)
    bpy.context.view_layer.objects.active = mesh
    if index:
        dec = mesh.modifiers.new("Reduce", "DECIMATE")
        dec.ratio = ratio
        bpy.ops.object.modifier_apply(modifier=dec.name)
    groups = [mesh.vertex_groups.new(name=k) for k in ("Base", "Tip")]
    for v in mesh.data.vertices:
        t = min(1, max(0, 2 * (v.co.z - lo) / (hi - lo) - 0.5))
        for group, w in zip(groups, (1 - t, t)):
            group.add([v.index], w, "REPLACE")
    mesh.parent = rig
    mesh.modifiers.new("Skin", "ARMATURE").object = rig
    rig.select_set(True)
    bpy.ops.export_scene.gltf(filepath=str(out / f"lod{index}.glb"), use_selection=True)
