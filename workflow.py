"""Shared entry points for Blender background examples."""
import hashlib
import json
from pathlib import Path
import sys

import bpy
from mathutils import Vector


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def start():
    args = sys.argv[sys.argv.index("--") + 1:]
    config = json.loads(Path(args[0]).read_text(encoding="utf8"))
    out = Path(args[1]).resolve()
    out.mkdir(parents=True, exist_ok=False)
    return config, out


def camera(eye, target, lens):
    bpy.ops.object.camera_add(location=eye)
    obj = bpy.context.object
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat("-Z", "Y").to_euler()
    obj.data.lens = lens
    bpy.context.scene.camera = obj
    return obj


def area(position, target, watts, size, tint):
    bpy.ops.object.light_add(type="AREA", location=position)
    lamp = bpy.context.object
    lamp.rotation_euler = (Vector(target) - lamp.location).to_track_quat("-Z", "Y").to_euler()
    lamp.data.energy = watts
    lamp.data.size = size
    lamp.data.color = tint
    return lamp


def cube(position, dimensions):
    bpy.ops.mesh.primitive_cube_add(location=position)
    obj = bpy.context.object
    obj.dimensions = dimensions
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return obj


def render(config, out, sources, recipe):
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = config["samples"]
    scene.cycles.seed = 17
    scene.cycles.use_denoising = True
    scene.render.resolution_x, scene.render.resolution_y = config["size"]
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    dest = out / "frame.png"
    scene.render.filepath = str(dest)
    bpy.ops.render.render(write_still=True)
    cam = scene.camera
    record = dict(tool="Blender Cycles", version=bpy.app.version_string,
                  settings={k: v for k, v in config.items() if k not in ("glb", "hdr", "blend")},
                  camera_matrix=[list(row) for row in cam.matrix_world], lens_mm=cam.data.lens,
                  view_transform=scene.view_settings.view_transform, seed=17,
                  inputs={k: digest(v) for k, v in sources.items()},
                  script_sha256=digest(recipe), helper_sha256=digest(__file__),
                  output_sha256=digest(dest), frame=scene.frame_current)
    (out / "frame.png.prov.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf8")
