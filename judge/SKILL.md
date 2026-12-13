---
name: judge
description: Inspect a packed scene from its render camera with the authored lights and world.
---

# Site camera check

Inspect a packed scene from its render camera with the authored lights and world.

```sh
blender --background --factory-startup --disable-autoexec --python-exit-code 1 --python judge/run.py -- judge/example.json result-judge
```

The example uses the factory cube. For a site scene, set `demo` to false and add `blend` with the packed scene filename. Set `camera` to the exact object name and `frame` to the review frame. Use the original image dimensions. A missing camera is an error. The script adds no lights and saves no scene edits. It uses Cycles, so compare the frame with the live engine before approving reflections or exposure. Review the PNG beside its JSON camera matrix.
