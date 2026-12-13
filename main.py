"""An original inspired-by perfume recipe, written for home mixing.

Writes the recipe to /output/entry.txt (MAKEFUN_OUTPUT_DIR overrides the
directory for a local run). Deterministic, standard library only.
"""

import os

RECIPE = (
    "Orchard Dusk — an original inspired-by blend (not the commercial formula), "
    "about 25 ml. Into a clean dark glass bottle pour 22 ml perfumer's "
    "alcohol (or high-proof vodka). Add, in this order: 5 drops bergamot and "
    "4 Sicilian orange; then 4 jasmine, 3 rose and 2 lychee fragrance oil; "
    "then 4 patchouli, 2 vetiver, 3 vanilla and 4 white musk oil. Cap and "
    "swirl gently. Rest dark and cool 7 days, swirling daily; add 2 ml "
    "distilled water, rest 2 more days. Mist wrists and neck sides; do not "
    "rub, it crushes the top notes. Patch-test first, keep off broken skin, keep "
    "citrus-sprayed skin out of strong sun, and store away from heat — it is "
    "flammable. It opens bright and orchard-fresh, blooms rose-jasmine in "
    "the middle, and dries down warm: patchouli, vanilla and clean musk."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {len(RECIPE)} characters to {path}")


if __name__ == "__main__":
    main()
