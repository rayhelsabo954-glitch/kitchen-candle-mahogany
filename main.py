# Kitchen Candle: writes the entry recipe (under the 1000-character
# cap) to entry.txt in the output directory, as the bounty requires.
# Standard library only; no network.
import os

ENTRY = """Mahogany Teakwood, Kitchen Edition — an original inspired-by blend from the public notes only (rich mahogany, black teakwood, dark oak, frosted lavender), never the proprietary formula. The woody base swallows cooking smells; a whisper of lavender keeps the kitchen fresh, not perfumey.

Makes one 220g candle in a 70mm jar:
- 202g soy-coconut wax
- 18g fragrance oil (8% of the candle): 7g mahogany, 5g black teakwood, 4g dark oak, 2g frosted lavender
- 1 CD-12 cotton wick, stuck dead-centre

1. Melt wax in a jug in simmering water to 80C; never direct flame.
2. Off heat, cool to 65C, add fragrance, stir gently 2 minutes so the woods bind before the lavender lifts.
3. At 60C pour slowly down the jar wall; centre the wick with a peg across the rim.
4. Leave untouched 24 hours, lid, and cure 7 days before lighting for full throw.

Safety: trim wick to 5mm before every burn, burn max 4 hours on a heatproof surface, never unattended, stop with 10mm wax left."""


def main():
    # Bounty cap is 1000 characters; fail loudly rather than submit
    # an over-length entry if the copy is edited later.
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
