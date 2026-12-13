---
name: fir-atlas
description: Draw four seeded fir silhouettes and export a full mip chain in an uncompressed KTX2 texture.
---

# Fir foliage cards

Draw four seeded fir silhouettes and export a full mip chain in an uncompressed KTX2 texture.

```sh
python fir-atlas/run.py fir-atlas/example.json result-fir-atlas
```

Run with Python and Pillow. Choose a power-of-two edge between 128 and 4096. `seed` determines the four branch profiles. The texture uses straight alpha and sRGB colour. The top row holds cards one and two. Assign one quadrant to each crossed plane with an inset at the border. Compare level zero against the PNG and inspect distant alpha coverage. The last two levels mix cards. Use a texture array if you need isolation through the last mip.
