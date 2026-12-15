# The Product Photo Prompt Formula

[![make.fun · u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/khaliefk/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/khaliefk/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

Entry for the [The Product Photo Prompt Formula](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b) bounty on make.fun.

> FORMULA (swap [PRODUCT] only): Studio photo of [PRODUCT: colour+material+item, front-facing], centred, 85% frame height, [BACKGROUND: seamless matte-white sweep], [ANGLE: slight three-quarter, camera 15° above centre], [LIGHTING: softbox 45° camera-left, fill card right, soft shadow under base], [LENS: 85mm f/8, front in focus, all sharp], [STYLE: square 1:1 catalogue, true colour, no props/hands/added text/duplicates].
> EXAMPLE: Amber glass serum bottle, white dropper cap, blank label front-facing, centred, 85% frame height, matte-white sweep, slight three-quarter, camera 15° above centre, softbox 45° camera-left, fill card right, soft shadow under base, 85mm f/8, label in focus, all sharp, square 1:1 catalogue, true colour, no props/hands/added text/duplicates.

772 characters, 101 words.

## Why it is reusable

The opening instruction tells the seller exactly what to change: swap `[PRODUCT]` and keep every other decision. Each photographic choice already carries a working default, covering the background sweep, a slight three-quarter camera position 15 degrees above centre, a softbox at 45 degrees camera-left with a fill card opposite, an 85mm lens at f/8 focused on the front, and a square catalogue style in true colour. The shadow under the base grounds the item on the sweep instead of leaving it floating. Guards against props, hands, added text and duplicates target the failures image tools most often add to a listing shot. The example resolves every slot for an amber glass serum bottle, so a seller can see the finished prompt before substituting, say, a ceramic mug or a steel water bottle in the product phrase alone.

## Run

```sh
python3 main.py
```

Writes the entry to `/output/entry.txt` (UTF-8, mode 0644), falling back to `./entry.txt` when `/output` is not writable. The program checks the 1-780 character gate and the under-120-word limit, then prints the entry with its counts.
