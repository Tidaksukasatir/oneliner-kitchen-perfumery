"""Kitchen Perfumery entry: one original inspired-by DIY perfume recipe.

Writes the recipe text to entry.txt in MAKEFUN_OUTPUT_DIR (default /output),
as the make.fun program/v1 harness expects. Standard library only, no network.
"""

import os
from pathlib import Path

ENTRY = (
    "Golden Hour, an original inspired-by blend for one clean 30 ml glass "
    "spray bottle: Base drops\u2014musk 6, vanilla 5, cedar 3, blackberry 2. "
    "Heart\u2014jasmine 8, lily-of-the-valley 6, tuberose 5, freesia 4, "
    "rose 5, orchid 3, plum 3, violet 3. "
    "Top\u2014pear 6, melon 5, magnolia 4, peach 4, mandarin 5, bergamot 5. "
    "Add the base fragrance oils to the bottle and swirl, then add the "
    "heart, then the top, so the florals lead and the bright fruit lifts "
    "them. Pour in 26 ml perfumer's alcohol through a small funnel, cap, "
    "and shake gently until clear. Macerate in a dark cupboard 14 days, "
    "shaking once daily, then label with the date. Patch-test one drop "
    "inside the elbow for 24 hours; do not use if it itches or reddens, "
    "and keep away from flame and eyes."
)

MAX_CHARS = 900


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
