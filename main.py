#!/usr/bin/env python3
"""Good Girl-inspired kitchen perfumery recipe.

Writes one DIY recipe (<=1000 chars) to /output/entry.txt.
The recipe text is built from a structured ingredient table (note,
grams, role); validation parses the printed gram weights back out of
the text and asserts the oils sum to 6.0 g and the batch to 30.0 g.
Uses only the seven public Good Girl notes, with grams for each,
beginner mixing/maceration steps, a curing time, patch-test safety,
a worked small-batch example, four failure fixes, and a storage note.
Deterministic, standard library only, no network.
"""

import os
import re

NOTES = [
    "almond",
    "coffee",
    "tuberose",
    "jasmine sambac",
    "tonka bean",
    "cacao",
    "vanilla",
]

# Structured formula: (note, grams, role). The recipe text is built from
# this table, so the printed weights can never drift from the formula.
# Oils sum to 6.0 g; +24.0 g perfumer alcohol = 30.0 g batch at 20%.
INGREDIENTS = [
    ("almond", 0.8, "top"),
    ("coffee", 1.0, "middle"),
    ("tuberose", 1.2, "heart"),
    ("jasmine sambac", 1.2, "heart"),
    ("tonka bean", 0.7, "base"),
    ("cacao", 0.5, "middle"),
    ("vanilla", 0.6, "base"),
]
ALCOHOL_G = 24.0
BATCH_G = 30.0


def _g(value):
    """Format a gram weight the way the recipe prints it (one decimal)."""
    return f"{value:.1f}"


def build_recipe():
    oils = ", ".join(f"{note} {_g(grams)}g" for note, grams, _ in INGREDIENTS)
    oil_total = sum(grams for _, grams, _ in INGREDIENTS)
    tester_oils = oil_total / 2
    tester_alcohol = ALCOHOL_G / 2
    return (
        f"Good Girl-Inspired Perfume ({_g(BATCH_G)[:-2]}g batch, 20%)\n"
        f"Oils {_g(oil_total)}g: {oils}. "
        f"Add perfumer alcohol {_g(ALCOHOL_G)}g; total {_g(BATCH_G)[:-2]}g. "
        f"15g tester: halve all ({_g(tester_oils)}g + "
        f"{_g(tester_alcohol)}g alcohol).\n"
        "Steps: 1) Weigh tonka bean, vanilla, cacao in glass; "
        "stir 1 min. 2) Add tuberose, jasmine sambac, stir 1 min. "
        "3) Add almond, coffee, stir 2 min. 4) Add alcohol slowly, cap, "
        "shake 30s. 5) Macerate dark, cool 14-21 days; shake daily "
        "7 days. 6) Strip-test; if harsh, +7 days.\n"
        "Safety: patch test 1 drop, inner elbow, 24h; stop on "
        "red/itchy/burning. Keep off broken skin/eyes, away from flames; "
        "max 20%. Vanilla, coffee, tonka may irritate sensitive skin; "
        "use less if unsure.\n"
        "Fixes: Too sweet: cut vanilla, tonka 0.2g each, add coffee "
        "0.2g. Coffee bitter: cut coffee 0.3g, add vanilla 0.2g, cure "
        "7 days. Florals lost: add tuberose, jasmine 0.3g each, cut "
        "cacao 0.2g. Fades fast: add tonka 0.2g, cure 7 days.\n"
        "Store dark, cool, sealed; use in 6 months."
    )


RECIPE = build_recipe()

FIX_LABELS = ["Too sweet", "Coffee bitter", "Florals lost", "Fades fast"]


def parse_note_grams(text):
    """Read each note's gram weight back out of the printed recipe text.

    The oils line is the first '<note> <grams>g' match for every note, so
    later fix adjustments (e.g. 'add tonka 0.2g') cannot shadow it.
    """
    lower = text.lower()
    parsed = {}
    for note in NOTES:
        match = re.search(rf"{re.escape(note)} (\d+(?:\.\d+)?)g\b", lower)
        assert match, f"no gram weight printed for {note}"
        parsed[note] = float(match.group(1))
    return parsed


def validate(text):
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, limit 1000"
    assert text.strip(), "recipe is only whitespace"

    lower = text.lower()
    for note in NOTES:
        assert note in lower, f"missing note: {note}"

    # Sum the grams as printed in the recipe, not as stored in the table,
    # then cross-check the two so a printing drift fails loudly.
    parsed = parse_note_grams(text)
    table = {note: grams for note, grams, _ in INGREDIENTS}
    assert parsed == table, f"printed grams {parsed} != formula {table}"

    oil_total = sum(parsed.values())
    assert abs(oil_total - 6.0) < 1e-9, f"oils sum to {oil_total}, expected 6.0"

    alcohol = re.search(r"perfumer alcohol (\d+(?:\.\d+)?)g\b", lower)
    assert alcohol, "perfumer alcohol weight not printed"
    alcohol_g = float(alcohol.group(1))
    assert abs(alcohol_g - ALCOHOL_G) < 1e-9, "printed alcohol != formula"

    batch = oil_total + alcohol_g
    assert abs(batch - BATCH_G) < 1e-9, f"batch sums to {batch}, expected 30.0"
    assert abs(oil_total / batch - 0.20) < 1e-9, "blend is not 20% of batch"
    assert "30g batch" in text, "total batch size not stated"

    tester = re.search(r"15g tester: halve all \((\d+\.\d)g \+ (\d+\.\d)g", lower)
    assert tester, "15g tester example missing or malformed"
    assert abs(float(tester.group(1)) - oil_total / 2) < 1e-9, "tester oils wrong"
    assert abs(float(tester.group(2)) - alcohol_g / 2) < 1e-9, "tester alcohol wrong"

    amounts = re.findall(r"\d+(?:\.\d+)?g\b", text)
    assert len(amounts) >= 9, f"only {len(amounts)} gram amounts found"

    assert re.search(r"\d+-\d+ days", text), "curing time in days missing"
    assert "macerate" in lower, "maceration step missing"
    assert "patch test" in lower, "patch-test safety missing"
    assert "broken skin" in lower, "broken-skin caution missing"
    assert "20%" in text, "dilution limit missing"
    for risky in ("vanilla", "coffee", "tonka"):
        assert risky in lower, f"safety caution missing for {risky}"
    assert "store dark" in lower and "6 months" in lower, "storage note missing"

    fixes = [label for label in FIX_LABELS if label in text]
    assert len(fixes) >= 4, f"only {len(fixes)} failure fixes, need >=4"

    steps = re.findall(r"[1-6]\)", text)
    assert len(steps) >= 6, f"only {len(steps)} numbered steps, need 6"
    return amounts, parsed, oil_total, batch


def main():
    amounts, parsed, oil_total, batch = validate(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)
    print(f"chars: {len(RECIPE)}")
    print(f"amounts: {len(amounts)}")
    print("notes: " + ", ".join(f"{n}={parsed[n]:.1f}g" for n in NOTES))
    print(f"oils parsed from text: {oil_total:.1f}g; batch: {batch:.1f}g")
    print(f"fixes: {len(FIX_LABELS)}; storage: OK")


if __name__ == "__main__":
    main()
