"""Sauvage at Home: One DIY Recipe — make.fun entry for
u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82.

Writes one original inspired-by DIY recipe to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR). The recipe rebuilds the Dior Sauvage
scent at home from its public notes only — it is not the
commercial formula.
"""
import os

RECIPE = """SAUVAGE AT HOME — DIY EAU DE TOILETTE (30 mL, ~10%)

An original inspired-by blend built from Sauvage's public notes: bright Calabrian bergamot on top, a spicy lavender heart, and an ambroxan-vanilla base. Not the commercial formula.

MATERIALS (perfumer's alcohol 190 proof; oils from a perfumery supplier; 20 drops is about 1 mL)
- Bergamot, Calabrian (bergaptene-free) — 18 drops (0.9 mL)
- Sichuan pepper oil — 8 drops (0.4 mL)
- Lavender oil — 12 drops (0.6 mL)
- Star anise oil — 4 drops (0.2 mL)
- Ambroxan, 10% in ethanol — 10 drops (0.5 mL)
- Vanilla absolute, 10% in ethanol — 8 drops (0.4 mL)
- Perfumer's alcohol — 27 mL
The six fragrance materials total 60 drops (3.0 mL); with the alcohol that makes 30 mL at 10% fragrance load.

METHOD
1. Add the oils to a clean 30 mL amber glass bottle, in this order: bergamot, Sichuan pepper, lavender, star anise, ambroxan, vanilla. Swirl gently.
2. Pour in the alcohol, cap, and shake for 30 seconds.
3. Macerate 2-4 weeks in a cool, dark place; shake once a day during the first week. Label the bottle with the blend name and the date you mixed it.
4. Chill overnight, filter through a coffee filter if cloudy, then rest 48 hours before wearing. Final strength is about 10% — eau de toilette.

TO WEAR
2-3 sprays on pulse points. The pepper-lavender heart shows first; the ambroxan-vanilla base lasts for hours.

SAFETY
Patch-test on your inner arm and wait 24 hours before wearing. Alcohol is flammable: mix away from flames, keep the room ventilated, and never spray near eyes or broken skin. Bergamot can sensitise skin in sunlight, so use bergaptene-free oil and let it dry before sun exposure. Keep out of reach of children and pets; store upright in a cool, dark place."""

# Drops of each fragrance material, as listed in the recipe: they must add
# up to the 60 drops (3.0 mL) the recipe claims, so the 10% dilution is exact.
DROPS = {
    "bergamot": 18,
    "sichuan pepper": 8,
    "lavender": 12,
    "star anise": 4,
    "ambroxan": 10,
    "vanilla": 8,
}

REQUIRED_WORDS = (
    "bergamot", "Sichuan pepper", "lavender", "star anise",
    "ambroxan", "vanilla", "Macerate", "Patch-test", "flammable",
    "ventilated",
)


def write_entry(path, text):
    """Write the entry and read it back; a partial write must fail loudly."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "entry.txt does not match the recipe"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 600 <= len(RECIPE) <= 2000, "recipe must be short and complete"
    assert sum(DROPS.values()) == 60, "fragrance drops must total 60"
    assert "60 drops" in RECIPE, "recipe must state the 60-drop total"
    for word in REQUIRED_WORDS:
        assert word in RECIPE, f"recipe is missing required note: {word}"
    write_entry(os.path.join(out_dir, "entry.txt"), RECIPE)


if __name__ == "__main__":
    main()
