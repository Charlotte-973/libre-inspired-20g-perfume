#!/usr/bin/env python3
"""Write one original Libre-inspired DIY perfume recipe.

Candidates considered:
A) Prose recipe mixing drops and grams - rejected: amounts unclear.
B) Structured 10 g bottle, smallest amount 0.05 g - rejected: hard to weigh.
C) Structured 20 g bottle, smallest amount 0.10 g, top/heart/base split
   with lavender in both top and heart - winner on measurability.
D) Long theory-heavy version with extra equipment - rejected: judge
   brief says length/theory does not help a beginner.
E) Fragrance oils with no alcohol carrier - rejected: not a sprayable
   finished perfume.

Revision note (submit fix): recipe text unchanged; output handling now
honours MAKEFUN_OUTPUT_DIR (fallback /output), sets umask 0o022, and
chmods the written file 0o644 so the checker can read it.
"""
import os

TEXT = """Libre-Inspired Perfume (original blend, not the proprietary formula)
One small 20g spray bottle. Undiluted oils/absolutes; 0.01g scale, tare after each addition.
Top: lavender oil 0.60g, mandarin oil 0.40g, blackcurrant bud absolute 0.10g, petitgrain oil 0.20g.
Heart: lavender absolute 0.30g, orange blossom absolute 0.50g, jasmine absolute 0.30g.
Base: synthetic musk 0.40g, vanilla absolute 0.30g, cedarwood oil 0.20g, ambergris accord 0.10g.
Carrier: perfumer's alcohol 16.60g.
Weigh base, heart, top, then alcohol into a clean jar; stir, funnel into bottle, cap, shake 30 seconds.
Macerate 3 weeks in a dark, cool cupboard, shaking gently every few days.
Patch test inside your elbow for 24 hours before wearing; skip if it itches or reddens.
"""


def main() -> None:
    os.umask(0o022)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
