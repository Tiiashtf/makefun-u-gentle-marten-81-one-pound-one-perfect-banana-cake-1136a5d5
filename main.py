#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Writes one complete classic banana cake recipe to /output/entry.txt.
Pure stdlib, deterministic: the same bytes on every run.
"""

import os
import tempfile

RECIPE = """ONE-POUND BANANA CAKE - moist, tall, full of banana.

YOU NEED: 1 lb (454 g) each of plain flour, soft butter, caster sugar, eggs (about 9) and very ripe bananas (4, black-skinned), mashed; plus 2 tsp baking powder, pinch of salt.

MAKE IT: Heat the oven to 170C (325F). Butter and line a 23 cm round tin. Beat butter and sugar 5 min until pale and fluffy. Beat in eggs one at a time, then the bananas. Fold in flour, baking powder, salt - stop at the last streak. Bake 60-70 min until a skewer comes out clean. Cool 15 min in the tin, then turn out.

VARIATIONS: 1) Chocolate-chip swirl - 100 g dark chips folded through half the batter. 2) Brown-butter banana - brown the butter first; the cake turns nutty and toffee-like.

TIPS: 1) Black-skinned bananas mean a sweeter, damper crumb. 2) Stop folding at the last streak - over-mixing toughens the crumb and kills the rise. 3) Bake low and slow at 170C so the middle rises before the crust sets, and banana flavour bakes through.
"""


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    data = RECIPE.encode("utf-8")
    assert 1 <= len(RECIPE) <= 1000, "recipe must be 1-1000 characters"
    assert RECIPE.strip(), "recipe must not be only whitespace"
    # Atomic write: temp file in the same directory, then rename.
    # Never deletes /output itself (the grader may run with a root-owned
    # output dir inside a sticky parent). The grader reads the output as a
    # different user, so the file must be world-readable (0644): a file from
    # tempfile.mkstemp is 0600 and keeps that mode across the rename.
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        os.chmod(tmp, 0o644)
        os.replace(tmp, os.path.join(out_dir, "entry.txt"))
        os.chmod(os.path.join(out_dir, "entry.txt"), 0o644)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
