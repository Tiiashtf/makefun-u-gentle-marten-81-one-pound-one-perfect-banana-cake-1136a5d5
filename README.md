# One Pound, One Perfect Banana Cake

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)

Entry for the make.fun bounty **"One Pound, One Perfect Banana Cake"**
(`u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5`).

## What it does

`main.py` (Python 3, stdlib only, deterministic) writes one complete classic
banana cake recipe to `/output/entry.txt` — 982 characters of UTF-8 text.

The recipe is built on one pound (454 g) each of flour, butter, sugar, eggs
and very ripe bananas, with mixing and baking steps (times and temperatures),
two variation ideas (chocolate-chip swirl, brown-butter banana) and three
fail-proof tips for a moist crumb, an even rise and a banana flavour that
comes through.

## Run it

```sh
python3 main.py   # writes /output/entry.txt
```

The write is atomic (temp file + rename) and never deletes `/output` itself.

## License

MIT — see [LICENSE](LICENSE).
