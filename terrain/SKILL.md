---
name: terrain
description: Generate a square terrain mesh with matching edge heights from periodic seeded waves.
---

# Tiled terrain

Generate a square terrain mesh with matching edge heights from periodic seeded waves.

```sh
blender --background --factory-startup --disable-autoexec --python-exit-code 1 --python terrain/run.py -- terrain/example.json result-terrain
```

Set `cells` between 2 and 512, `width` in metres and `height` to the amplitude of the first wave. Keep the seed fixed to reproduce terrain. Adjacent copies translate by one width. Check the opposite edge heights and UV corners. Smooth shading is local to the mesh, so weld boundaries or recompute seam normals after joining tiles.
