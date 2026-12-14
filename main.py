#!/usr/bin/env python3
"""Write the product-photo prompt formula entry to /output/entry.txt."""

import os

ENTRY = (
    "FORMULA: Studio product photo of [PRODUCT: color+material+item], centered, "
    "fills 80% of frame, [LIGHTING: soft diffused key light upper-left, gentle "
    "fill right, soft contact shadow, controlled reflections], [BACKGROUND: "
    "seamless matte #F2F2F2 backdrop], [ANGLE: three-quarter, 30° above eye "
    "level], [LENS: 85mm f/8], [STYLE: clean e-commerce, square 1:1, crisp "
    "texture, accurate color, no props/hands/text].\n"
    "EXAMPLE: Studio product photo of matte black wireless earbuds case, "
    "centered, fills 80% of frame, soft diffused key light upper-left, gentle "
    "fill right, soft contact shadow, controlled reflections, seamless matte "
    "#F2F2F2 backdrop, three-quarter, 30° above eye level, 85mm f/8, clean "
    "e-commerce, square 1:1, crisp texture, accurate color, no props/hands/text."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 780, f"entry is {len(ENTRY)} characters, need 1-780"
    assert len(ENTRY.split()) < 120, f"entry is {len(ENTRY.split())} words, need <120"
    ENTRY.encode("utf-8")  # raises if not encodable as UTF-8

    path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)

    print(ENTRY)
    print(f"\n[{len(ENTRY)} characters, {len(ENTRY.split())} words, UTF-8 -> {path}]")


if __name__ == "__main__":
    main()
