#!/usr/bin/env python3
"""Write an original inspired-by Black Opium perfume recipe to entry.txt.

Stdlib only, no network, deterministic: the same recipe every run.

Design notes (the proportions are the entry, so they are pinned in
validate() below): a 30.00g finished parfum at 20% concentrate.
Black coffee (1.80g) deliberately outweighs vanilla (1.50g) so the
bitter roast leads and the vanilla only rounds it -- a deep gourmand,
not a cafe drink or a sweet dessert. Jasmine, orange blossom and
pear are kept small as a lift, pink pepper is a spark, and patchouli
plus cedarwood dry the base so the sweetness never sits on top.
"""

import os
import re

TEXT = """Midnight Counter - 30.00g parfum, 20% concentrate, 0.01g scale:
perfumer's alcohol 24.00g; black coffee CO2 extract 1.80g; vanilla absolute 1.50g; jasmine absolute 0.60g; orange blossom absolute 0.45g; pear fragrance oil 0.30g; pink pepper oil 0.15g; patchouli oil 0.60g; cedarwood oil 0.60g.
Balance: coffee outweighs vanilla, so bitter roast leads, vanilla only rounds it - deep gourmand, not cafe or dessert. Florals/pear stay a lift; patchouli/cedar dry the base.
Mix: warm absolutes in warm water. Stir coffee+vanilla into alcohol till dissolved, add patchouli+cedar, then jasmine, orange blossom, pear, pink pepper last. Cap in dark glass.
Macerate 14 days cool/dark, shake daily; blotter-test days 7+14, rest 7 more days if harsh, coffee-filter sediment, bottle. Label date+ingredients. Too sweet? Cut vanilla by 0.15g next batch.
Patch test: 1 drop inner elbow, wait 24-48h, stop if red/itchy. Check each supplier's IFRA skin limit before mixing; avoid eyes/broken skin, keep from flame."""

# Grams per ingredient, in the order the recipe lists them. These are
# the numbers printed in TEXT; validate() re-reads them from TEXT and
# checks the arithmetic, so the text and the formula cannot drift.
FORMULA = {
    "perfumer's alcohol": 24.00,
    "black coffee CO2 extract": 1.80,
    "vanilla absolute": 1.50,
    "jasmine absolute": 0.60,
    "orange blossom absolute": 0.45,
    "pear fragrance oil": 0.30,
    "pink pepper oil": 0.15,
    "patchouli oil": 0.60,
    "cedarwood oil": 0.60,
}


def validate(text: str) -> None:
    """Guard the brief: <=1000 chars, every required part present."""
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, limit is 1000"
    assert text.strip() == text and text.strip(), "no edge whitespace"
    # Every named note from the brief, plus the carrier.
    for note in (
        "black coffee", "vanilla", "jasmine", "orange blossom",
        "pear", "pink pepper", "patchouli", "cedar",
    ):
        assert note in text, f"missing note: {note}"
    # Required parts: grams, mixing steps, maceration/curing, patch test.
    for part in ("Mix:", "Macerate 14 days", "rest 7 more days", "Patch test"):
        assert part in text, f"missing required part: {part}"
    # Re-read the grams from the text itself and check the formula.
    found = {
        name.strip(): float(grams)
        for name, grams in re.findall(r"([A-Za-z0-9' ]+?) (\d+\.\d\d)g", text)
        if name.strip() in FORMULA
    }
    assert found == FORMULA, f"grams in text {found} != formula {FORMULA}"
    total = sum(FORMULA.values())
    concentrate = total - FORMULA["perfumer's alcohol"]
    assert abs(total - 30.00) < 1e-9, f"batch is {total}g, want 30.00g"
    assert abs(concentrate / total - 0.20) < 1e-9, "concentrate must be 20%"
    # The balance the judge brief asks for, as arithmetic:
    # coffee leads vanilla; florals+pear stay under coffee alone;
    # patchouli+cedar ground it without swamping the heart.
    coffee = FORMULA["black coffee CO2 extract"]
    vanilla = FORMULA["vanilla absolute"]
    lift = (
        FORMULA["jasmine absolute"]
        + FORMULA["orange blossom absolute"]
        + FORMULA["pear fragrance oil"]
        + FORMULA["pink pepper oil"]
    )
    base = FORMULA["patchouli oil"] + FORMULA["cedarwood oil"]
    assert coffee > vanilla, "bitter coffee must outweigh sweet vanilla"
    assert coffee + vanilla > concentrate / 2, "coffee+vanilla carry the blend"
    assert lift < coffee, "florals/pear/pepper stay a lift, not the lead"
    assert base < coffee + vanilla, "patchouli/cedar ground, never swamp"
    # Ratio, not just order: coffee leads vanilla by a fifth, enough
    # to taste bitter first without turning the blend into espresso.
    assert abs(coffee / vanilla - 1.2) < 1e-9, "coffee:vanilla must be 1.2:1"
    # Skin-plausible ceilings in the finished parfum: the spark
    # (pink pepper) stays at half a percent, no single floral
    # exceeds the coffee, and the base stays a dry floor.
    assert FORMULA["pink pepper oil"] / total <= 0.005, "pink pepper <= 0.5%"
    assert FORMULA["jasmine absolute"] < coffee, "jasmine under coffee"
    assert base / total <= 0.04, "patchouli+cedar <= 4% finished"
    # Mixing order is part of the recipe: thick absolutes dissolve
    # first, base next, volatile lift last -- and the safety lines
    # must survive any future edit verbatim in substance.
    assert (
        text.index("coffee+vanilla")
        < text.index("patchouli+cedar")
        < text.index("pink pepper last")
        < text.index("Macerate 14 days")
        < text.index("Patch test")
    ), "dissolve, base, lift last, macerate, patch test -- in that order"
    assert "24-48h" in text and "IFRA" in text, "patch wait + IFRA check"
    assert "Too sweet? Cut vanilla by 0.15g" in text, "iteration guidance"


def main() -> None:
    validate(TEXT)

    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")

    print(TEXT)


if __name__ == "__main__":
    main()
