import sys
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import bpy
from workflow import camera, render, start

cfg, out = start()
sources = {}
if cfg.get("demo"):
    bpy.context.scene.camera.name = "render_cam"
else:
    sources["blend"] = str(Path(cfg["blend"]).resolve(strict=True))
    bpy.ops.wm.open_mainfile(filepath=sources["blend"], load_ui=False, use_scripts=False)
scene = bpy.context.scene
obj = scene.objects.get(cfg["camera"])
if not obj or obj.type != "CAMERA":
    raise ValueError("The requested site camera is absent")
scene.frame_set(cfg["frame"])
scene.camera = obj
render(cfg, out, sources, __file__)
