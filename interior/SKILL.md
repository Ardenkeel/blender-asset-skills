---
name: interior
description: Render a furnished GLB with environment lighting, daylight panels and a gentle ceiling fill.
---

# Interior lighting

Render a furnished GLB with environment lighting, daylight panels and a gentle ceiling fill.

```sh
blender --background --factory-startup --disable-autoexec --python-exit-code 1 --python interior/run.py -- interior/example.json result-interior
```

The example creates a test corner. For an interior, turn off `demo` and add `glb` and `hdr` filenames. A suitable CC0 environment is [Meadow by Poly Haven](https://polyhaven.com/a/meadow). Use Blender coordinates in metres, Z up, after import. Set `eye`, `target`, focal length in millimetres and the output size to the reference view. Position each square panel at a window facing into the room. Its energy is 100 W per square metre. Set `windows` to an empty list for environment and fill alone. Place `fill` below the ceiling. Set `bevel_mm` to zero for silhouette comparisons. Use 128 or more samples for finals.

Compare the frame with the source at matching dimensions. Inspect verticals, cabinet corners and glass. The sidecar binds the frame, source files, settings and scripts by hash. Record direction and permissions separately.
