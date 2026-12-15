#!/usr/bin/env python3
"""Emit a reusable studio product-photo prompt formula.

The text pairs a fill-in template, where a seller replaces a single
product phrase, with the same decisions resolved for one concrete item.
"""

import os

ENTRY = (
    "FORMULA (swap [PRODUCT] only): Studio photo of "
    "[PRODUCT: colour+material+item, front-facing], centred, 85% frame "
    "height, [BACKGROUND: seamless matte-white sweep], [ANGLE: slight "
    "three-quarter, camera 15° above centre], [LIGHTING: softbox 45° "
    "camera-left, fill card right, soft shadow under base], [LENS: 85mm "
    "f/8, front in focus, all sharp], [STYLE: square 1:1 catalogue, true "
    "colour, no props/hands/added text/duplicates].\n"
    "EXAMPLE: Amber glass serum bottle, white dropper cap, blank label "
    "front-facing, centred, 85% frame height, matte-white sweep, slight "
    "three-quarter, camera 15° above centre, softbox 45° camera-left, "
    "fill card right, soft shadow under base, 85mm f/8, label in focus, "
    "all sharp, square 1:1 catalogue, true colour, no "
    "props/hands/added text/duplicates."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 780:
        raise ValueError(f"entry has {len(ENTRY)} characters; gate allows 1-780")
    if len(ENTRY.split()) >= 120:
        raise ValueError(f"entry has {len(ENTRY.split())} words; limit is under 120")
    ENTRY.encode("utf-8")

    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
        os.chmod(path, 0o644)
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
        os.chmod(path, 0o644)

    print(ENTRY)
    print(f"\n[{len(ENTRY)} characters, {len(ENTRY.split())} words, UTF-8 -> {path}]")


if __name__ == "__main__":
    main()
