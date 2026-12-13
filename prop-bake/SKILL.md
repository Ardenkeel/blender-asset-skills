---
name: prop-bake
description: Project rounded edges to the UVs of a static prop after explicit opt-in.
---

# Prop normal bake

Project rounded edges to the UVs of a static prop after explicit opt-in.

```sh
blender --background --factory-startup --disable-autoexec --python-exit-code 1 --python prop-bake/run.py -- prop-bake/example.json result-prop-bake
```

The example opts into a bevel bake on a cube. Set `bake` to false to exercise refusal. For your own prop set `demo` to false, add `glb` and the imported mesh `object` name. Use unit scale and non-overlapping UVs split at hard edges. `crease` is in degrees and `radius` is in scene units. Start below half the thickness of the thinnest feature. The projection distance is four radii.

Connect `normal.png` as non-colour data through a tangent Normal Map node on `prop.glb`. Inspect seams and concave edges in raking light. Materials are omitted from the exported mesh.
