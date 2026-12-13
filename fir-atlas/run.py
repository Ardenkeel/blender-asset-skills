"""Generate four fir cards and an uncompressed sRGB KTX2 with all mip levels."""
import json
from math import cos, sin
from pathlib import Path
import random
import struct
import sys

from PIL import Image, ImageDraw


def card(side, seed):
    rand = random.Random(seed)
    image = Image.new("RGBA", (side, side))
    pen = ImageDraw.Draw(image)

    def point(x, y):
        return round(x * side), round(y * side)

    def stroke(a, b, color, width):
        pen.line([point(*a), point(*b)], color, width=max(1, round(width * side)))

    bend = rand.uniform(-0.08, 0.08)
    stroke((0.5, 0.94), (0.5 + bend, 0.1), "#745134", 0.018)
    for i in range(13):
        t = i / 13
        for direction in (-1, 1):
            x, y = 0.5 + bend * t, 0.88 - 0.75 * t
            dx = direction * (0.29 - 0.22 * t) * rand.uniform(0.88, 1.13)
            dy = -0.18 + 0.09 * t
            stroke((x, y), (x + dx, y + dy), "#66502e", 0.009)
            for j in range(24):
                s = j / 24
                a, b = x + dx * s, y + dy * s
                angle = rand.uniform(-1.4, -0.9) if j % 2 else rand.uniform(0, 0.6)
                length = rand.uniform(0.035, 0.079) * (1 - s / 3)
                rgb = rand.choice(["#203c25", "#345738", "#547744", "#779058"])
                stroke((a, b), (a + direction * length * cos(angle), b + length * sin(angle)), rgb, 0.006)
    return image


def ktx2(levels):
    # KHR_DF_MODEL_RGBSDA, BT.709 primaries, sRGB transfer, straight alpha.
    samples = b"".join(struct.pack("<HBB4BII", 8*i, 7, channel, 0, 0, 0, 0, 0, 255)
                       for i, channel in enumerate((0, 1, 2, 0x1f)))
    descriptor = struct.pack("<IIHH4B4B8B", 92, 0, 2, 88, 1, 1, 2, 0,
                             0, 0, 0, 0, 4, 0, 0, 0, 0, 0, 0, 0) + samples
    n = len(levels)
    start = 80 + n * 24
    header = struct.pack("<12s13I2Q", b"\xabKTX 20\xbb\r\n\x1a\n", 43, 1, *levels[0].size,
                         0, 0, 1, n, 0, start, len(descriptor), 0, 0, 0, 0)
    payload = bytearray()
    entries = []
    for level in reversed(levels):
        data = level.tobytes()
        entries.append(struct.pack("<3Q", start + len(descriptor) + len(payload), len(data), len(data)))
        payload.extend(data)
    return header + b"".join(reversed(entries)) + descriptor + payload


def main(config, output):
    cfg = json.loads(Path(config).read_text(encoding="utf8"))
    size = cfg["size"]
    if not 128 <= size <= 4096 or size & (size - 1):
        raise ValueError("Use a power of two from 128 to 4096")
    out = Path(output)
    out.mkdir(parents=True, exist_ok=False)
    atlas = Image.new("RGBA", (size, size))
    half = size // 2
    for i in range(4):
        atlas.paste(card(half * 2, cfg["seed"] + i).resize((half, half), Image.Resampling.LANCZOS),
                    ((i % 2) * half, (i // 2) * half))
    atlas.save(out / "fir.png")
    levels = [atlas]
    while size > 1:
        size //= 2
        levels.append(levels[-1].resize((size, size), Image.Resampling.BOX))
    (out / "fir.ktx2").write_bytes(ktx2(levels))


if __name__ == "__main__":
    main(*sys.argv[1:])
