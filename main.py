"""Kitchen Candle: An Inspired-by Mahogany Teakwood Recipe.

Gate: 1..1000 characters. Brief: wax amount, fragrance load and
wick size in grams; short melting/mixing/pouring steps a
first-timer can follow; curing time; one burn-safety note. Notes
only from the public list: rich mahogany, black teakwood, dark
oak, frosted lavender. Original inspired-by blend, never the
proprietary formula.

Drafting notes (this session):
- Numbers must add up to a pourable candle: 200 g soy wax plus
  20 g fragrance oil is a 10% load, inside soy wax's usual
  6-12% window, filling a roughly 220 ml jar.
- Fragrance split mirrors the notes: mahogany and teakwood carry
  the blend (8 g + 7 g), dark oak deepens it (3 g), frosted
  lavender is the cool top note, kept small (2 g) so it lifts
  rather than turns soapy. Total exactly 20 g; audit proves it.
- Temperatures are the steps beginners get wrong: melt to 75 C,
  add fragrance at 65 C so it binds instead of burning off,
  pour at 55 C for a smooth top.
- Revision pass: named the wick by jar diameter (CD 18 for a
  70 mm jar) instead of a vague "medium wick".
"""

import hashlib
import os
import sys

# (fragrance note, grams) — sums to the 20 g load; audit proves it.
FRAGRANCE = [
    ("mahogany fragrance oil", 8),
    ("black teakwood fragrance oil", 7),
    ("dark oak fragrance oil", 3),
    ("frosted lavender fragrance oil", 2),
]
WAX_G = 200

ENTRY = """Inspired-by Mahogany Teakwood candle (one 220 ml jar):
200 g soy wax; 20 g fragrance oil (10% load): mahogany 8 g, black teakwood 7 g, dark oak 3 g, frosted lavender 2 g; one CD 18 wick for a 70 mm jar.
1. Stick the wick to the jar's centre; hold it straight with a pencil across the rim.
2. Melt the wax in a jug over simmering water to 75 C. Never melt wax directly over a flame.
3. Off the heat at 65 C, stir in the fragrance oils for a full minute.
4. Cool to 55 C, pour slowly into the jar, and leave undisturbed 24 hours.
5. Trim the wick to 5 mm. Cure 7 days before the first burn for the full scent.
Safety: burn on a heatproof surface away from drafts, never leave a lit candle unattended, and stop when 10 mm of wax remains."""


def audit(text):
    load = sum(g for _n, g in FRAGRANCE)
    checks = {
        "within_1000": 1 <= len(text) <= 1000,
        "load_20g_10pct": load == 20 and load * 10 == WAX_G,
        "all_notes": all(n.split()[0] in text for n, _g in FRAGRANCE),
        "wick_and_cure": "CD 18" in text and "Cure 7 days" in text,
        "safety": "never leave a lit candle unattended" in text,
    }
    return checks, hashlib.sha256(text.encode("utf-8")).hexdigest()


def main(argv):
    checks, digest = audit(ENTRY)
    if "--selftest" in argv or "--audit" in argv:
        assert all(checks.values()), checks
        print(f"selftest ok chars={len(ENTRY)} sha256={digest}")
        return 0
    if not all(checks.values()):
        raise SystemExit(f"gate audit failed: {checks}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
