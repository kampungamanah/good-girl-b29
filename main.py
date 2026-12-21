#!/usr/bin/env python3
"""Good Girl-inspired kitchen perfumery recipe.

Writes one DIY recipe (<=1000 chars) to /output/entry.txt.
Uses only the seven public Good Girl notes, with grams for each,
beginner mixing/maceration steps, a curing time, patch-test safety,
a worked small-batch example, and three failure fixes.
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

# Fragrance blend, grams. Sums to 6.0 g; +24.0 g alcohol = 30.0 g (20%).
GRAMS = {
    "almond": "0.8",
    "coffee": "1.0",
    "tuberose": "1.2",
    "jasmine sambac": "1.2",
    "tonka bean": "0.7",
    "cacao": "0.5",
    "vanilla": "0.6",
}

RECIPE = (
    "Good Girl-Inspired Perfume (30g batch, 20%)\n"
    "Oils 6.0g: almond 0.8g, coffee 1.0g, tuberose 1.2g, "
    "jasmine sambac 1.2g, tonka bean 0.7g, cacao 0.5g, vanilla 0.6g. "
    "Add perfumer's alcohol 24.0g; total 30g. "
    "15g tester: halve all grams (3.0g oils + 12.0g alcohol).\n"
    "Steps: 1) Weigh tonka bean, vanilla, cacao in clean glass "
    "bottle; stir 1 min. 2) Add tuberose, jasmine sambac; stir 1 min. "
    "3) Add almond, coffee; stir 2 min. 4) Add alcohol slowly, cap, "
    "shake 30 sec. 5) Macerate dark, cool 14-21 days; shake daily "
    "7 days, rest. 6) Paper-strip test; if harsh, cure 7 more days.\n"
    "Safety: patch test 1 drop, inner elbow, 24 hours; stop if "
    "red/itchy/burning. Keep off broken skin/eyes, away from flames; "
    "max 20% fragrance. Vanilla, coffee, tonka bean may irritate "
    "sensitive skin; use less if unsure.\n"
    "Fixes: Too sweet: cut vanilla, tonka bean 0.2g each, add coffee "
    "0.2g. Coffee too bitter: cut coffee 0.3g, add vanilla 0.2g, cure "
    "7 more days. Florals lost: add tuberose, jasmine sambac 0.3g "
    "each, cut cacao 0.2g."
)

FIX_LABELS = ["Too sweet", "Coffee too bitter", "Florals lost"]


def validate(text):
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, limit 1000"
    assert text.strip(), "recipe is only whitespace"

    lower = text.lower()
    for note in NOTES:
        assert note in lower, f"missing note: {note}"
        assert f"{note} {GRAMS[note]}g" in lower, f"missing grams for {note}"

    blend = sum(float(GRAMS[n]) for n in NOTES)
    assert abs(blend - 6.0) < 1e-9, f"blend sums to {blend}, expected 6.0"
    assert abs(blend + 24.0 - 30.0) < 1e-9, "batch total is not 30.0g"
    assert "30g batch" in text, "total batch size not stated"
    assert "15g" in text and "halve" in lower, "small-batch example missing"

    amounts = re.findall(r"\d+(?:\.\d+)?g\b", text)
    assert len(amounts) >= 9, f"only {len(amounts)} gram amounts found"

    assert re.search(r"\d+-\d+ days", text), "curing time in days missing"
    assert "macerate" in lower, "maceration step missing"
    assert "patch test" in lower, "patch-test safety missing"
    assert "broken skin" in lower, "broken-skin caution missing"
    assert "20%" in text, "dilution limit missing"
    for risky in ("vanilla", "coffee", "tonka bean"):
        assert risky in lower, f"safety caution missing for {risky}"

    fixes = [label for label in FIX_LABELS if label in text]
    assert len(fixes) >= 3, f"only {len(fixes)} failure fixes, need >=3"

    steps = re.findall(r"[1-6]\)", text)
    assert len(steps) >= 6, f"only {len(steps)} numbered steps, need 6"
    return amounts


def main():
    amounts = validate(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)
    print(f"chars: {len(RECIPE)}")
    print(f"amounts: {len(amounts)}")
    print("notes: " + ", ".join(f"{n}=OK" for n in NOTES))
    print(f"fixes: {len(FIX_LABELS)}")


if __name__ == "__main__":
    main()
