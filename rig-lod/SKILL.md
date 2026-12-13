---
name: rig-lod
description: Build a two-bone vertical bend rig and a reduced mesh for a static game prop.
---

# Rig and simplify

Build a two-bone vertical bend rig and a reduced mesh for a static game prop.

```sh
blender --background --factory-startup --disable-autoexec --python-exit-code 1 --python rig-lod/run.py -- rig-lod/example.json result-rig-lod
```

The example uses a sphere. For a prop, set `demo` to false and supply `glb` and `object`. Use a single unparented upright mesh without existing deformation. Choose a triangle `ratio` between zero and one. Both exports share the same vertical rest axis. The lower quarter follows Base and the upper quarter follows Tip. Test a small Tip bend on both files. Check joint weights, silhouette and actual triangle counts before setting a switch distance. This simple weighting suits upright props. Characters need authored joint placement.
