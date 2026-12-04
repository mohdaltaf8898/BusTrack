#!/usr/bin/env python3
"""Shrink the rendered PNG figures losslessly-for-the-eye: the diagrams use a
handful of flat colours, so a 256-colour palette keeps every anti-aliased edge
while cutting file size by more than half. Called by render.cjs when Pillow is
available; harmless to run again.

    python3 scripts/figures/optimize.py docs/figures/*.png
"""
import os
import sys

try:
    from PIL import Image
except ImportError:  # pragma: no cover - reported to the caller
    print("optimize.py: Pillow is not installed (pip install pillow); PNGs left as rendered", file=sys.stderr)
    sys.exit(0)

for path in sys.argv[1:]:
    before = os.path.getsize(path)
    image = Image.open(path).convert("RGB")
    palette = image.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    palette.save(path, optimize=True)
    after = os.path.getsize(path)
    print(f"{os.path.basename(path)}: {before // 1024} kB -> {after // 1024} kB")
