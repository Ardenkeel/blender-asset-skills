import math
import random
import sys
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import bpy
from workflow import start

cfg, out = start()
n = cfg["cells"]
if not 2 <= n <= 512 or cfg["width"] <= 0:
    raise ValueError("Use 2 to 512 cells and a positive width")
rng = random.Random(cfg["seed"])
waves = [(2 ** i, rng.random() * math.tau, rng.random() * math.tau)
         for i in range(min(6, int(math.log2(n))))]
verts, faces = [], []
for j in range(n + 1):
    for i in range(n + 1):
        u, v = (i % n) / n, (j % n) / n
        h = sum(math.sin(math.tau * u * f + a) * math.cos(math.tau * v * f + b) / f
                for f, a, b in waves)
        verts.append((cfg["width"] * i / n, cfg["width"] * j / n, h * cfg["height"]))
        if i < n and j < n:
            k = j * (n + 1) + i
            faces.append((k, k + 1, k + n + 2, k + n + 1))
bpy.ops.wm.read_factory_settings(use_empty=True)
mesh = bpy.data.meshes.new("Terrain")
mesh.from_pydata(verts, [], faces)
mesh.update()
mesh.shade_smooth()
uv = mesh.uv_layers.new()
for loop in mesh.loops:
    y, x = divmod(loop.vertex_index, n + 1)
    uv.data[loop.index].uv = (x / n, y / n)
obj = bpy.data.objects.new("Terrain", mesh)
bpy.context.collection.objects.link(obj)
bpy.ops.export_scene.gltf(filepath=str(out / "terrain.glb"))
