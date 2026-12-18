"""Kitchen Perfumery Black Opium inspired-by recipe entry.

Writes one beginner recipe card to /output/entry.txt. The mechanism is
an evaporation timeline: every publicly known Black Opium note is mapped
to the wear window where a beginner should smell it, so the grams are
checked against the scent's own clock instead of a static note list.
"""

import os

CARD = """Black Opium by the Clock: Pear to Patchouli
30.00g batch (~35ml, 20% concentrate), 0.01g scale.
0-15 min sparkle: pear accord (10% in DPG) 0.60g, pink pepper oil 0.15g.
15-90 min flowers over coffee: jasmine absolute 0.60g, orange blossom
absolute 0.45g, black coffee absolute 1.80g.
2-8h drydown: vanillin 1.20g, patchouli oil 0.30g, cedarwood oil 0.60g,
DPG 0.30g. Perfumer's alcohol (190-proof) 24.00g. Total: 6+24=30.00g.
1. Warm DPG+vanillin at 40C in a water bath, swirl clear; cool.
2. Add patchouli, cedar, coffee, vanilla mix, jasmine, orange blossom,
pear, pink pepper (base to top), swirling 10s after each.
3. Add alcohol slowly; funnel into a 50ml amber spray, label date.
Rest sealed, dark, cool: shake daily week 1, macerate 4 weeks
(test at 2, best 4-6). Coffee harsh at week 2? Vanilla rounds it by 4.
Safety: patch-test 1 spray, inner elbow, 24h; stop if red/itchy.
Keep from eyes, flame, children; never ingest. Check suppliers'
skin-use limits; skip if pregnant/allergic.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(CARD)

if __name__ == "__main__":
    main()
