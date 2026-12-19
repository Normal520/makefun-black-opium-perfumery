#!/usr/bin/env python3
"""Write a beginner DIY perfume recipe inspired by Black Opium's notes."""

import os

RECIPE = """Kitchen Perfumery: Inspired-by Black Opium (30.0g, ~15% concentrate)

Weigh on a 0.1g scale into a glass bottle:
Top: pear accord 0.4g; pink pepper oil 0.2g.
Heart: jasmine absolute 0.5g; orange blossom absolute 0.4g.
Base: coffee CO2 extract 1.2g; vanilla absolute 1.1g; patchouli oil 0.4g; cedarwood oil 0.3g.
Fragrance total 4.5g. Add perfumer's alcohol (190-proof ethanol) 25.5g. Total 30.0g (~35ml).

Add base, heart, then top to alcohol; cap, shake 1 minute, label date. Macerate 2-3 weeks cool and dark, shaking daily week one, then rest. If cloudy, chill and coffee-filter into a sprayer.

Safety: cosmetic-grade materials only; follow supplier/IFRA maxima and pre-dilute strong absolutes. Patch-test inside the elbow for 24 hours; never on broken skin; stop if irritation occurs. Keep from flame, eyes and children. Coffee-vanilla leads, white flowers are the heart, pear-pink pepper sparkles, patchouli-cedar grounds it.
"""


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        output_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
