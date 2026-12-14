# The Product Photo Prompt Formula

[![make.fun · u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/khaliefk/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/khaliefk/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

Entry for the [The Product Photo Prompt Formula](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b) bounty on make.fun.

> FORMULA: Studio product photo of [PRODUCT: color+material+item], centered, fills 80% of frame, [LIGHTING: soft diffused key light upper-left, gentle fill right, soft contact shadow, controlled reflections], [BACKGROUND: seamless matte #F2F2F2 backdrop], [ANGLE: three-quarter, 30° above eye level], [LENS: 85mm f/8], [STYLE: clean e-commerce, square 1:1, crisp texture, accurate color, no props/hands/text].
> EXAMPLE: Studio product photo of matte black wireless earbuds case, centered, fills 80% of frame, soft diffused key light upper-left, gentle fill right, soft contact shadow, controlled reflections, seamless matte #F2F2F2 backdrop, three-quarter, 30° above eye level, 85mm f/8, clean e-commerce, square 1:1, crisp texture, accurate color, no props/hands/text.

766 characters, 100 words.

## Why it is reusable

All five photographic decisions are labelled slots with a working default already inside: `[LIGHTING: soft diffused key light upper-left, gentle fill right, soft contact shadow, controlled reflections]`, `[BACKGROUND: seamless matte #F2F2F2 backdrop]`, `[ANGLE: three-quarter, 30° above eye level]`, `[LENS: 85mm f/8]`, and `[STYLE: clean e-commerce, square 1:1, crisp texture, accurate color, no props/hands/text]`, plus `[PRODUCT: color+material+item]`. Lighting describes the light's effect, not studio gear, so nothing extra gets rendered. For a new product the seller swaps the product phrase (and the background hex if wanted) and keeps every other default as-is: "amber glass serum bottle" drops into the same sentence and nothing else is rewritten. The example is the formula with every slot resolved for a matte black wireless earbuds case, a small product a seller can paste into an image tool today.

## Run

```sh
python3 main.py
```

Writes the entry to `/output/entry.txt` (UTF-8), falling back to `./entry.txt` when `/output` is not writable, validates 1-780 characters and under 120 words, and prints it with its counts.
