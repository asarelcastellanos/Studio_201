#!/usr/bin/env python3
"""Check chart colors for contrast, color blindness, and grayscale.

Usage: check_colors.py BACKGROUND name=#hex name=#hex ...

Differences are distances in OKLab, times 100. Color blindness uses the
Machado, Oliveira and Fernandes (2009) matrices at full severity.
"""

import itertools
import math
import sys

CLOSE = 7  # Below this, two filled blocks are hard to tell apart.
VIEWS = {
    "normal": ((1, 0, 0), (0, 1, 0), (0, 0, 1)),
    "deutan": (
        (0.367322, 0.860646, -0.227968),
        (0.280085, 0.672501, 0.047413),
        (-0.011820, 0.042940, 0.968881),
    ),
    "protan": (
        (0.152286, 1.052583, -0.204868),
        (0.114503, 0.786281, 0.099216),
        (-0.003882, -0.048116, 1.051998),
    ),
    "tritan": (
        (1.255528, -0.076749, -0.178779),
        (-0.078411, 0.930809, 0.147602),
        (0.004733, 0.691367, 0.303900),
    ),
    "gray": ((0.2126, 0.7152, 0.0722),) * 3,
}


def linear(color):
    """Turn #rgb or #rrggbb into linear light."""
    digits = color.lstrip("#")
    if len(digits) == 3:
        digits = "".join(c * 2 for c in digits)
    if len(digits) != 6:
        raise ValueError(f"not a hex color: {color}")
    channels = [int(digits[i : i + 2], 16) / 255 for i in (0, 2, 4)]
    return [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]


def contrast(a, b):
    low, high = sorted(
        sum(w * c for w, c in zip(VIEWS["gray"][0], linear(color))) for color in (a, b)
    )
    return (high + 0.05) / (low + 0.05)


def oklab(color, view):
    rgb = linear(color)
    r, g, b = (min(1, max(0, sum(w * c for w, c in zip(row, rgb)))) for row in VIEWS[view])
    x = (0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b) ** (1 / 3)
    y = (0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b) ** (1 / 3)
    z = (0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b) ** (1 / 3)
    return (
        0.2104542553 * x + 0.7936177850 * y - 0.0040720468 * z,
        1.9779984951 * x - 2.4285922050 * y + 0.4505937099 * z,
        0.0259040371 * x + 0.7827717662 * y - 0.8086757660 * z,
    )


def main(args):
    if len(args) < 2 or not all("=" in a for a in args[1:]):
        sys.exit(__doc__)
    background, colors = args[0], dict(a.split("=", 1) for a in args[1:])
    print(f"Contrast on {background}: 3 for shapes, 4.5 for text")
    for name, color in colors.items():
        ratio = contrast(color, background)
        ink = max(
            ("white", "black"), key=lambda n: contrast(color, {"white": "#fff"}.get(n, "#000"))
        )
        verdict = "low" if ratio < 3 else "shapes only" if ratio < 4.5 else "ok"
        print(f"  {name:12}{color:9}{ratio:6.2f}  {verdict}, use {ink} text on it")
    print("\nDifference between pairs\n  " + " " * 24 + "".join(f"{v:>8}" for v in VIEWS))
    for (a, x), (b, y) in itertools.combinations(colors.items(), 2):
        gaps = [100 * math.dist(oklab(x, v), oklab(y, v)) for v in VIEWS]
        bad = [v for v, gap in zip(VIEWS, gaps) if gap < CLOSE]
        note = "  close: " + ", ".join(bad) if bad else ""
        print(f"  {a + ' / ' + b:24}" + "".join(f"{gap:8.1f}" for gap in gaps) + note)


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except ValueError as error:
        sys.exit(str(error))
